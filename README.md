https://rohanabraham1612-consumer-need-gap-finder-app-4lz29g.streamlit.app

**What are customers asking for that nobody is building?**

This tool analyzes 6,000 reviews of competitor products across 15 Indian D2C
brands (Mamaearth, WOW Skin Science, The Derma Co, Minimalist, HealthKart,
etc.) to identify which unmet consumer needs represent the biggest product
opportunities.

## Problem

Each review is tagged with one or more of 15 "unmet need" categories
(e.g. `ingredient_transparency`, `allergen_labeling`, `price_value_mismatch`).
Not all needs are equal — a need mentioned frequently, by very unhappy
customers, and validated by other shoppers' helpful votes represents a bigger
opportunity than one that's rare or has mixed reception.

## Scoring formula

For each of the 15 categories:

```
score = frequency × (5 − avg_rating) × avg_helpful_votes
```

- **frequency** — how many reviews mention this need
- **avg_rating** — average star rating of reviews mentioning it (lower = more
  frustrated customers, so `5 - avg_rating` rewards frustration)
- **avg_helpful_votes** — average helpful votes on those reviews (a proxy for
  how many other shoppers agree this is a real problem)

The 15 categories are ranked by score, and the top 5 scores are summed to
produce the final answer.

## Result

**Sum of top 5 need-gap scores: 425930.45**

| Rank | Category | Frequency | Avg Rating | Avg Helpful Votes | Score |
|---|---|---|---|---|---|
| 1 | Ingredient Transparency | 611 | 2.09 | 49.69 | 88440.65 |
| 2 | Vegan Certification | 579 | 2.07 | 51.84 | 88032.06 |
| 3 | Subscription Flexibility | 588 | 2.17 | 50.58 | 84218.42 |
| 4 | Result Tracking | 585 | 2.20 | 50.88 | 83398.48 |
| 5 | Personalization Demand | 598 | 2.18 | 48.57 | 81840.84 |

**Takeaway:** the top opportunity clusters aren't about product formulation
at all — they're about *trust and control*: customers want brands to be
transparent about ingredients, prove ethical/vegan claims, let them manage
subscriptions on their own terms, show that products are actually working,
and offer something tailored to them rather than one-size-fits-all. None of
the top 5 are "make the product better" — they're "treat me as an informed,
individual customer."

## Data validation

Before trusting the result, the dataset was checked for:
- Missing/null `detected_unmet_needs`, `rating`, or `helpful_votes` fields — none found
- Rating range sanity (confirmed 1–5, no outliers)
- Multi-tag reviews handled correctly (reviews can carry 0–4 need tags each;
  category frequencies therefore don't sum to 6,000, which is expected)

## Project structure

```
├── app.py                      # Streamlit dashboard (main deliverable)
├── analyze.py                  # Standalone CLI script — same logic, prints ranked table + answer
├── npd_competitor_reviews.json # Source dataset (6,000 reviews)
├── requirements.txt
└── README.md
```

## Running locally

```bash
pip install -r requirements.txt
streamlit run app.py
```

Or to just get the answer without the UI:

```bash
python analyze.py
```

## Live demo

https://rohanabraham1612-consumer-need-gap-finder-app-4lz29g.streamlit.app

## Tech notes

- Built with Python + Streamlit + Plotly.
- Score computation is O(n × 15) — a single pass over the 6,000 reviews per
  category. At this scale it runs in well under a second; if the dataset were
  much larger, a single pass building a category→review index up front would
  be the next optimization.
- AI assistance (Claude) was used to help write and debug the code, per the
  challenge's stated rules — the dataset itself was never pasted into an LLM;
  all computation happens locally over the full file.
