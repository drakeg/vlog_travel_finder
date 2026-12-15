"""Offline tests for the opt-in Nominatim-compatible geocoding adapter."""
import io
import json
from urllib.parse import parse_qs, urlsplit

import pytest

from vlog_site.services import filming_geocoding


def test_geocoder_cache_and_throttle_are_bounded(monkeypatch):
    filming_geocoding._CACHE.clear()
    monkeypatch.setattr(filming_geocoding, "_LAST_QUERY_AT", None)
    calls = []

    class Response:
        def __enter__(self): return self
        def __exit__(self, *_): return False
        def read(self, length):
            return io.BytesIO(json.dumps([{"lat": "34.69", "lon": "-84.48", "display_name": "Ellijay, Georgia", "osm_type": "node", "osm_id": 3}]).encode()).read(length)

    monkeypatch.setattr(filming_geocoding, "urlopen", lambda request, timeout: (calls.append(request), Response())[1])
    options = {"endpoint": "https://geo.example.test/search", "user_agent": "VlogTravelFinder/1.0"}
    first = filming_geocoding.geocode_location("Ellijay, Georgia", **options)
    second = filming_geocoding.geocode_location("ellijay, georgia", **options)
    assert first == second
    assert len(calls) == 1


def test_normalize_geocoding_results_rejects_invalid_and_duplicate_coordinates():
    payload = [
        {"osm_type": "node", "osm_id": 10, "lat": "34.70", "lon": "-84.48", "display_name": "Ellijay, Georgia, USA"},
        {"osm_type": "node", "osm_id": 10, "lat": "34.70", "lon": "-84.48", "display_name": "Duplicate"},
        {"osm_type": "way", "osm_id": 11, "lat": "nan", "lon": "1", "display_name": "Invalid"},
        {"osm_type": "way", "osm_id": 12, "lat": "100", "lon": "1", "display_name": "Invalid"},
        {"osm_type": "way", "osm_id": 13, "lat": "34.71", "lon": "-84.49", "display_name": "Second place"},
    ]
    results = filming_geocoding.normalize_geocoding_results(payload)
    assert len(results) == 2
    assert results[0]["latitude"] == 34.7
    assert results[0]["osm_url"] == "https://www.openstreetmap.org/node/10"


def test_geocoder_rejects_unconfigured_and_unsafe_endpoints():
    with pytest.raises(filming_geocoding.GeocodingUnavailable):
        filming_geocoding.geocode_location("Ellijay GA", endpoint="", user_agent="VTF")
    with pytest.raises(filming_geocoding.GeocodingUnavailable):
        filming_geocoding.geocode_location("Ellijay GA", endpoint="http://example.com/search", user_agent="VTF")
    with pytest.raises(ValueError):
        filming_geocoding.geocode_location("x", endpoint="https://example.com/search", user_agent="VTF")


def test_geocoder_rejects_invalid_provider_payload(monkeypatch):
    class Response:
        def __enter__(self): return self
        def __exit__(self, *_): return False
        def read(self, size): return b'{"unexpected":true}'
    monkeypatch.setattr(filming_geocoding, "urlopen", lambda *a, **k: Response())
    filming_geocoding._CACHE.clear()
    monkeypatch.setattr(filming_geocoding, "_LAST_QUERY_AT", None)
    with pytest.raises(filming_geocoding.GeocodingUnavailable):
        filming_geocoding.geocode_location("Ellijay, GA", endpoint="https://example.test/search", user_agent="VTF")
