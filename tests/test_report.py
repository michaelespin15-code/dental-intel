from report.builder import generate_report, report_filename


def build(tmp_path, **metrics):
    target = {"metrics": {"name": "Example Dental", **metrics}, "reviews": []}
    path = generate_report(target, [], {"strengths": ["<script>alert(1)</script>"]}, output_dir=str(tmp_path))
    with open(path, encoding="utf-8") as report:
        return report.read()


def test_model_output_is_escaped(tmp_path):
    html = build(tmp_path)
    assert "<script>" not in html
    assert "&lt;script&gt;" in html


def test_missing_rating_shows_as_not_available(tmp_path):
    assert "<td>n/a</td>" in build(tmp_path, google_rating=None)


def test_filename_is_safe_for_any_clinic_name():
    assert report_filename("A/B Dental (5th Ave.)") == "a_b_dental_5th_ave_intel.html"
    assert report_filename("!!!") == "clinic_intel.html"
