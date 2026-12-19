"""Opt-in OSRM round-trip duration adapter; no default provider."""
import json
import math
from urllib.parse import urlsplit
from urllib.request import Request, urlopen


class RoutingUnavailable(RuntimeError):
    pass


def round_trip_minutes(points, *, endpoint, user_agent):
    """Return ordered leg minutes, including return to origin. Never guess."""
    if not 2 <= len(points) <= 13:
        raise ValueError('Provide an origin and 1–12 stops')
    coordinates = []
    for lat, lon in points:
        lat, lon = float(lat), float(lon)
        if not math.isfinite(lat) or not math.isfinite(lon) or not -90 <= lat <= 90 or not -180 <= lon <= 180:
            raise ValueError('Invalid coordinates')
        coordinates.append(f'{lon:.6f},{lat:.6f}')
    parsed = urlsplit(endpoint or '')
    if not parsed.hostname or parsed.username or parsed.password or parsed.query or parsed.fragment or not user_agent.strip():
        raise RoutingUnavailable('Configure a routing provider')
    if parsed.scheme != 'https' and not (parsed.scheme == 'http' and parsed.hostname in {'localhost', '127.0.0.1', '::1'}):
        raise RoutingUnavailable('Unsafe routing endpoint')
    url = endpoint.rstrip('/') + '/route/v1/driving/' + ';'.join(coordinates + coordinates[:1]) + '?overview=false&steps=false&alternatives=false'
    try:
        with urlopen(Request(url, headers={'User-Agent': user_agent, 'Accept': 'application/json'}), timeout=8) as response:
            raw = response.read(262145)
        if len(raw) > 262144:
            raise ValueError('Oversized response')
        payload = json.loads(raw)
        if payload['code'] != 'Ok':
            raise ValueError('No route')
        legs = payload['routes'][0]['legs']
        if len(legs) != len(points):
            raise ValueError('Incomplete route')
        seconds = [leg['duration'] for leg in legs]
        if any(type(s) not in (int, float) or not math.isfinite(s) or s < 0 for s in seconds):
            raise ValueError('Invalid duration')
        return {'leg_minutes': [math.ceil(s / 60) for s in seconds], 'source': 'OSRM / OpenStreetMap contributors', 'limitations': 'Estimated driving durations; traffic, RV restrictions and access are unverified.'}
    except (OSError, ValueError, TypeError, KeyError, IndexError, OverflowError) as exc:
        raise RoutingUnavailable('Routing unavailable; retain manual estimates') from exc
