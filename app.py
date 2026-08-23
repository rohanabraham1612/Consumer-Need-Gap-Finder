"""
Consumer Need-Gap Finder
------------------------
Analyzes 6,000 competitor reviews across 15 Indian D2C brands to find
which "unmet consumer needs" are most common, most frustrating, and
most validated by other shoppers.

Score formula (given by the problem):
    score = frequency x (5 - avg_rating) x avg_helpful_votes
"""

import json
import pandas as pd
import plotly.express as px
import streamlit as st

DATA_PATH = "npd_competitor_reviews.json"

CATEGORIES = [
    "ingredient_transparency", "side_effect_concern", "efficacy_timeline",
    "packaging_sustainability", "price_value_mismatch", "fragrance_sensitivity",
    "dosage_confusion", "combination_guidance", "skin_type_mismatch",
    "subscription_flexibility", "travel_size_demand", "vegan_certification",
    "allergen_labeling", "result_tracking", "personalization_demand",
]

# Human-readable labels for the chart/table, matching the brief's examples
CATEGORY_LABELS = {
    "ingredient_transparency": "Ingredient Transparency",
    "side_effect_concern": "Side Effect Concern",
    "efficacy_timeline": "Efficacy Timeline",
    "packaging_sustainability": "Packaging Sustainability",
    "price_value_mismatch": "Price-Value Mismatch",
    "fragrance_sensitivity": "Fragrance Sensitivity",
    "dosage_confusion": "Dosage Confusion",
    "combination_guidance": "Combination Guidance",
    "skin_type_mismatch": "Skin Type Mismatch",
    "subscription_flexibility": "Subscription Flexibility",
    "travel_size_demand": "Travel Size Demand",
    "vegan_certification": "Vegan Certification",
    "allergen_labeling": "Allergen Labeling",
    "result_tracking": "Result Tracking",
    "personalization_demand": "Personalization Demand",
}


@st.cache_data
def load_reviews(path: str):
    with open(path) as f:
        return json.load(f)


def compute_scores(reviews) -> pd.DataFrame:
    rows = []
    for category in CATEGORIES:
        matches = [r for r in reviews if category in r["detected_unmet_needs"]]
        frequency = len(matches)
        if frequency == 0:
            avg_rating, avg_helpful, score = 0.0, 0.0, 0.0
        else:
            avg_rating = sum(r["rating"] for r in matches) / frequency
            avg_helpful = sum(r["helpful_votes"] for r in matches) / frequency
            score = frequency * (5 - avg_rating) * avg_helpful
        rows.append({
            "Category": CATEGORY_LABELS[category],
            "Frequency": frequency,
            "Avg Rating": round(avg_rating, 2),
            "Avg Helpful Votes": round(avg_helpful, 2),
            "Score": round(score, 2),
        })
    df = pd.DataFrame(rows).sort_values("Score", ascending=False).reset_index(drop=True)
    df.insert(0, "Rank", df.index + 1)
    return df


def main():
    st.set_page_config(page_title="Consumer Need-Gap Finder", layout="wide")

    st.title("Consumer Need-Gap Finder 🔍")
    st.caption(
        "What are customers asking that none of the brands are building? "
        "Analysis of 6,000 reviews across 15 Indian D2C skincare/wellness brands."
    )

    reviews = load_reviews(DATA_PATH)
    df = compute_scores(reviews)
    top5 = df.head(5)
    top5_sum = top5["Score"].sum()

    col1, col2, col3 = st.columns(3)
    col1.metric("Reviews analyzed", f"{len(reviews):,}")
    col2.metric("Need categories", len(CATEGORIES))
    col3.metric("Sum of Top 5 Scores", f"{top5_sum:,.2f}")

    st.divider()

    st.subheader("Need-Gap Score by Category")
    st.caption("Score = frequency × (5 − avg rating) × avg helpful votes. Top 5 highlighted.")

    df["Highlight"] = df["Rank"].apply(lambda r: "Top 5" if r <= 5 else "Other")
    fig = px.bar(
        df.sort_values("Score"),
        x="Score", y="Category", orientation="h",
        color="Highlight",
        color_discrete_map={"Top 5": "#2563eb", "Other": "#cbd5e1"},
    )
    fig.update_layout(showlegend=False, height=500, margin=dict(l=0, r=0, t=10, b=0))
    st.plotly_chart(fig, use_container_width=True)

    st.subheader("Full Breakdown")
    st.dataframe(
        df[["Rank", "Category", "Frequency", "Avg Rating", "Avg Helpful Votes", "Score"]],
        use_container_width=True,
        hide_index=True,
    )

    st.subheader("Top 5 Opportunity Areas")
    for _, row in top5.iterrows():
        with st.container(border=True):
            c1, c2 = st.columns([3, 1])
            c1.markdown(f"**#{row['Rank']} — {row['Category']}**")
            c1.caption(
                f"{row['Frequency']} mentions · avg rating {row['Avg Rating']}/5 "
                f"· avg {row['Avg Helpful Votes']} helpful votes"
            )
            c2.metric("Score", f"{row['Score']:,.2f}")


if __name__ == "__main__":
    main()
