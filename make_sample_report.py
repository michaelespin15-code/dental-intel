"""Build docs/sample-report.html from made-up clinics, with no API calls."""
from report.builder import generate_report

TARGET = {"metrics": {"name": "Example Dental", "google_rating": 4.2, "review_count": 87,
                      "photo_count": 4, "price_tier": 2, "open_now": True}, "reviews": []}
COMPETITORS = [
    {"metrics": {"name": "Sample Smiles", "address": "12 Example Ave", "google_rating": 4.8,
                 "review_count": 412, "photo_count": 10}},
    {"metrics": {"name": "Placeholder Family Dental", "address": "90 Example Blvd", "google_rating": 4.5,
                 "review_count": 156, "photo_count": 10}},
]
ANALYSIS = {
    "overall_position": "Well liked by the patients who review it, but it has about a fifth of the reviews "
                        "of the strongest clinic nearby.",
    "strengths": ["Reviewers name the hygienists", "Same-week emergency visits"],
    "weaknesses": ["87 reviews against 412 nearby", "Only 4 photos on the listing"],
    "competitor_threats": ["Sample Smiles: higher rating on far more reviews"],
    "quick_wins": ["Ask for a review at checkout", "Add photos of the office and staff"],
    "sentiment_breakdown": {"positive_themes": ["Gentle cleanings", "Friendly front desk"],
                            "negative_themes": ["Late starts", "Billing surprises"]},
}

if __name__ == "__main__":
    print(generate_report(TARGET, COMPETITORS, ANALYSIS, output_dir="docs"))
