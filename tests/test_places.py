import pytest

from scraper import places


class FakeResponse:
    def __init__(self, body):
        self.body = body

    def raise_for_status(self):
        pass

    def json(self):
        return self.body


def stub_google(monkeypatch, body):
    calls = []

    def fake_get(url, params, timeout):
        calls.append({"url": url, "params": params, "timeout": timeout})
        return FakeResponse(body)

    monkeypatch.setattr(places.requests, "get", fake_get)
    return calls


def test_rejected_key_raises_instead_of_looking_like_no_results(monkeypatch):
    stub_google(monkeypatch, {"status": "REQUEST_DENIED", "error_message": "bad key"})
    with pytest.raises(RuntimeError, match="REQUEST_DENIED"):
        places.find_clinic("Smile Dental", "Austin, TX")


def test_no_match_returns_none(monkeypatch):
    calls = stub_google(monkeypatch, {"status": "ZERO_RESULTS", "candidates": []})
    assert places.find_clinic("Nowhere Dental", "Austin, TX") is None
    assert calls[0]["timeout"] == 10


def test_target_clinic_is_not_its_own_competitor(monkeypatch):
    nearby = [{"place_id": str(n)} for n in range(8)]
    stub_google(monkeypatch, {"status": "OK", "results": nearby})
    competitors = places.find_competitors(30.2, -97.7, exclude_place_id="0")
    assert [c["place_id"] for c in competitors] == ["1", "2", "3", "4", "5"]
