import json
import pytest
from vlog_site.services import filming_routing as routing


def test_round_trip_includes_return_and_rounds_up(monkeypatch):
    class Response:
        def __enter__(self): return self
        def __exit__(self, *_): return False
        def read(self, size):
            return json.dumps({'code': 'Ok', 'routes': [{'legs': [{'duration': 61}, {'duration': 120}]}]}).encode()
    def fake_open(request, timeout):
        assert '/-80.000000,35.000000;-81.000000,36.000000;-80.000000,35.000000?' in request.full_url
        assert timeout == 8
        return Response()
    monkeypatch.setattr(routing, 'urlopen', fake_open)
    result = routing.round_trip_minutes([(35, -80), (36, -81)], endpoint='https://routing.example.test', user_agent='VTF-Test')
    assert result['leg_minutes'] == [2, 2]
    assert 'OpenStreetMap' in result['source']


def test_invalid_coordinates_and_unconfigured_provider():
    with pytest.raises(ValueError):
        routing.round_trip_minutes([(100, 0), (0, 0)], endpoint='', user_agent='VTF')
    with pytest.raises(routing.RoutingUnavailable):
        routing.round_trip_minutes([(0, 0), (1, 1)], endpoint='', user_agent='VTF')


def test_provider_failure_preserves_manual_fallback(monkeypatch):
    def fail(*args, **kwargs): raise TimeoutError()
    monkeypatch.setattr(routing, 'urlopen', fail)
    with pytest.raises(routing.RoutingUnavailable, match='manual estimates'):
        routing.round_trip_minutes([(0, 0), (1, 1)], endpoint='https://routing.example.test', user_agent='VTF')
