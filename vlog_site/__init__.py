import os
import click
import hashlib
import hmac
from flask import Flask
from flask import request
from sqlalchemy import select
from werkzeug.security import generate_password_hash

from .db import init_db
from .db import get_session
from .blueprints.admin import admin_bp
from .blueprints.auth import auth_bp
from .blueprints.public import public_bp
from .blueprints.filming import filming_bp
from .context import inject_globals
from .csrf import init_csrf
from .models import PageView, User


APP_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_SQLITE_PATH = os.path.join(os.path.dirname(APP_DIR), "instance", "vlog_site.sqlite")
REPO_DIR = os.path.dirname(APP_DIR)


def _env_bool(name: str, default: bool = False) -> bool:
    raw = os.environ.get(name)
    if raw is None:
        return default
    return raw.strip().lower() in {"1", "true", "yes", "on"}


def _env_int(name: str, default: int) -> int:
    raw = os.environ.get(name)
    if raw is None:
        return default
    try:
        return int(raw.strip())
    except ValueError:
        return default


def _validate_production_config(app: Flask) -> None:
    """Reject deployment settings that would expose production sessions."""
    if os.environ.get("APP_ENV", "development").strip().lower() != "production":
        return

    secret = app.config.get("SECRET_KEY") or ""
    if (
        len(secret) < 32
        or secret.lower().startswith(("dev", "test", "change-me", "replace-with"))
        or secret == "docker-compose-dev-secret"
    ):
        raise RuntimeError(
            "Production requires a strong SECRET_KEY (at least 32 characters, "
            "not an example or development value)"
        )
    if not app.config.get("CSRF_ENABLED"):
        raise RuntimeError("CSRF_ENABLED must be true in production")
    if not app.config.get("SESSION_COOKIE_SECURE"):
        raise RuntimeError("SESSION_COOKIE_SECURE must be true in production")
    if _env_bool("FLASK_DEBUG", False):
        raise RuntimeError("FLASK_DEBUG must be disabled in production")


def create_app() -> Flask:
    app = Flask(
        __name__,
        instance_relative_config=True,
        template_folder=os.path.join(REPO_DIR, "templates"),
        static_folder=os.path.join(REPO_DIR, "static"),
    )
    os.makedirs(app.instance_path, exist_ok=True)

    app.config.from_mapping(
        SECRET_KEY=os.environ.get("SECRET_KEY", "dev"),
        DATABASE_URL=os.environ.get("DATABASE_URL", f"sqlite:///{DEFAULT_SQLITE_PATH}"),
        CSRF_ENABLED=os.environ.get("CSRF_ENABLED", "true").lower()
        not in {"0", "false", "no", "off"},
        SESSION_COOKIE_HTTPONLY=True,
        SESSION_COOKIE_SAMESITE="Lax",
        SESSION_COOKIE_SECURE=_env_bool("SESSION_COOKIE_SECURE", False),
        SECURITY_HSTS_ENABLED=_env_bool("SECURITY_HSTS_ENABLED", False),
        SECURITY_HSTS_MAX_AGE=_env_int("SECURITY_HSTS_MAX_AGE", 31536000),
        FILMING_LIVE_DISCOVERY_ENABLED=_env_bool("FILMING_LIVE_DISCOVERY_ENABLED", False),
        FILMING_OVERPASS_URL=os.environ.get("FILMING_OVERPASS_URL", "").strip(),
        FILMING_OSM_USER_AGENT=os.environ.get(
            "FILMING_OSM_USER_AGENT",
            "VlogTravelFinder-FilmingPlanner/1.0 (+https://github.com/drakeg/vlog_travel_finder)",
        ),
        FILMING_GEOCODING_ENABLED=_env_bool("FILMING_GEOCODING_ENABLED", False),
        FILMING_GEOCODING_URL=os.environ.get("FILMING_GEOCODING_URL", "").strip(),
    )

    _validate_production_config(app)

    init_db(app)
    init_csrf(app)

    @app.after_request
    def _log_page_view(response):
        try:
            path = request.path or ""
            if (
                path.startswith("/admin")
                or path.startswith("/static")
                or path.startswith("/uploads")
                or path == "/favicon.ico"
            ):
                return response

            if request.method not in {"GET", "HEAD"}:
                return response

            db = get_session(app)

            ip = request.headers.get("X-Forwarded-For", request.remote_addr or "")
            ip = (ip.split(",")[0] if ip else "").strip()
            secret = (app.config.get("SECRET_KEY") or "").encode("utf-8")
            ip_hash = None
            if ip and secret:
                ip_hash = hmac.new(secret, ip.encode("utf-8"), hashlib.sha256).hexdigest()

            country = request.headers.get("CF-IPCountry") or request.headers.get("X-Country")
            if country:
                country = country.strip()[:16]

            db.add(
                PageView(
                    path=path,
                    method=request.method,
                    status_code=int(getattr(response, "status_code", 0) or 0),
                    referrer=(request.referrer or "")[:500] or None,
                    user_agent=(request.headers.get("User-Agent") or "")[:500] or None,
                    ip_hash=ip_hash,
                    country=country,
                )
            )
            db.commit()
        except Exception:
            pass
        return response

    @app.after_request
    def _security_headers(response):
        response.headers["X-Content-Type-Options"] = "nosniff"
        response.headers["X-Frame-Options"] = "SAMEORIGIN"
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        response.headers["Permissions-Policy"] = (
            "camera=(), microphone=(), geolocation=()"
        )
        if app.config.get("SECURITY_HSTS_ENABLED"):
            max_age = max(0, int(app.config.get("SECURITY_HSTS_MAX_AGE", 31536000)))
            response.headers["Strict-Transport-Security"] = (
                f"max-age={max_age}; includeSubDomains"
            )
        return response

    @app.cli.command("init-db")
    def init_db_command() -> None:
        init_db(app)
        print("Database is ready")

    @app.cli.command("upgrade-db")
    def upgrade_db_command() -> None:
        init_db(app)
        print("Database schema is up to date")

    @app.cli.command("create-admin")
    def create_admin_command() -> None:
        db = get_session(app)
        email = input("Admin email: ").strip()
        password = input("Admin password: ").strip()
        if not email or not password:
            raise SystemExit("email/password required")

        existing = db.execute(select(User).where(User.email == email)).scalars().first()
        if existing:
            raise SystemExit("email already exists")

        db.add(User(email=email, password_hash=generate_password_hash(password), role="admin"))
        db.commit()
        print("Admin user created")

    @app.cli.command("promote-admin")
    @click.argument("email")
    def promote_admin_command(email: str) -> None:
        db = get_session(app)
        email = (email or "").strip()
        if not email:
            raise SystemExit("email required")

        user = db.execute(select(User).where(User.email == email)).scalars().first()
        if user is None:
            raise SystemExit("user not found")

        user.role = "admin"
        db.commit()
        print("User promoted to admin")

    app.register_blueprint(public_bp)
    app.register_blueprint(filming_bp)
    app.register_blueprint(auth_bp)
    app.register_blueprint(admin_bp)
    app.context_processor(inject_globals)

    return app
