import requests
from config import GOOGLE_PLACES_KEY, COMPETITOR_LIMIT, SEARCH_RADIUS_METERS

OK_STATUSES = {"OK", "ZERO_RESULTS"}


def fetch_places_json(url: str, params: dict) -> dict:
    resp = requests.get(url, params=params, timeout=10)
    resp.raise_for_status()
    body = resp.json()
    if body.get("status") not in OK_STATUSES:
        raise RuntimeError(f"Google Places returned {body.get('status')}: {body.get('error_message', 'no detail')}")
    return body


def find_clinic(name: str, location: str) -> dict | None:
    search_url = "https://maps.googleapis.com/maps/api/place/findplacefromtext/json"
    params = {
        "input": f"{name} dental {location}",
        "inputtype": "textquery",
        "fields": "place_id,name,formatted_address,geometry",
        "key": GOOGLE_PLACES_KEY,
    }
    resp = fetch_places_json(search_url, params)
    candidates = resp.get("candidates", [])
    return candidates[0] if candidates else None


def find_competitors(lat: float, lng: float, exclude_place_id: str) -> list[dict]:
    nearby_url = "https://maps.googleapis.com/maps/api/place/nearbysearch/json"
    params = {
        "location": f"{lat},{lng}",
        "radius": SEARCH_RADIUS_METERS,
        "keyword": "dental clinic",
        "key": GOOGLE_PLACES_KEY,
    }
    resp = fetch_places_json(nearby_url, params)
    results = resp.get("results", [])
    competitors = [r for r in results if r.get("place_id") != exclude_place_id]
    return competitors[:COMPETITOR_LIMIT]


def get_place_details(place_id: str) -> dict:
    details_url = "https://maps.googleapis.com/maps/api/place/details/json"
    params = {
        "place_id": place_id,
        "fields": "name,rating,user_ratings_total,price_level,opening_hours,photos,reviews,formatted_address,url",
        "key": GOOGLE_PLACES_KEY,
    }
    resp = fetch_places_json(details_url, params)
    return resp.get("result", {})
