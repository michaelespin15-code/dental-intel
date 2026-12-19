# dental-intel

Command-line tool that compares a dental clinic with the five nearest competitors. It pulls ratings, hours and
reviews from the Google Places API, asks an LLM for a structured comparison, and writes a one-page HTML report.

I built it after working on data pipelines for dental clients, where most practices could not say how they
compared with the clinic a mile away.

![Sample report, made-up clinics](docs/sample-report.png)

*Sample output. The clinics and figures are made up; `make_sample_report.py` regenerates it without an API key.*

## How it works

```
clinic name + city
  -> scraper/places.py     find the clinic, then competitors within 8 km
  -> scraper/google.py     reduce each listing to the fields that matter
  -> analysis/claude.py    one prompt, JSON back
  -> report/builder.py     HTML report in output/
```

## Run it

```bash
git clone https://github.com/michaelespin15-code/dental-intel.git
cd dental-intel
pip install -r requirements.txt
cp .env.example .env        # add your Google Places and Anthropic keys
python main.py "Smile Dental" "Austin, TX"
```

Tests need no keys and make no network calls: `pip install pytest && python -m pytest`

## Design notes

- **A rejected API key is an error, not an empty result.** Places returns HTTP 200 with `REQUEST_DENIED` in the
  body, which otherwise looks the same as "clinic not found".
- **Everything in the report is HTML-escaped.** Review text and model output are both untrusted input.

## Limits

- Places returns at most 5 reviews and 10 photos per listing, so review themes come from a small sample and
  "10 photos" means "10 or more".
- The analysis is not scored against a labelled set. Treat it as a first draft for a person to check.
