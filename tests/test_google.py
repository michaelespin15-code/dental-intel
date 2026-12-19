from scraper.google import extract_clinic_metrics, extract_google_reviews


def test_short_reviews_are_dropped():
    details = {"reviews": [{"text": "Great!"}, {"text": "Waited forty minutes past my appointment time."}]}
    assert len(extract_google_reviews(details)) == 1


def test_metrics_survive_a_sparse_listing():
    metrics = extract_clinic_metrics({"name": "Example Dental"})
    assert metrics["photo_count"] == 0
    assert metrics["google_rating"] is None
