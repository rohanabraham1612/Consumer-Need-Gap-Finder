import json

CATEGORIES = [
    "ingredient_transparency", "side_effect_concern", "efficacy_timeline",
    "packaging_sustainability", "price_value_mismatch", "fragrance_sensitivity",
    "dosage_confusion", "combination_guidance", "skin_type_mismatch",
    "subscription_flexibility", "travel_size_demand", "vegan_certification",
    "allergen_labeling", "result_tracking", "personalization_demand",
]

def load_reviews(path):
    with open(path) as f:
        return json.load(f)

def compute_scores(reviews):
    results = []
    for category in CATEGORIES:
        matches = [r for r in reviews if category in r["detected_unmet_needs"]]
        frequency = len(matches)
        if frequency == 0:
            avg_rating = 0
            avg_helpful = 0
            score = 0
        else:
            avg_rating = sum(r["rating"] for r in matches) / frequency
            avg_helpful = sum(r["helpful_votes"] for r in matches) / frequency
            score = frequency * (5 - avg_rating) * avg_helpful
        results.append({
            "category": category,
            "frequency": frequency,
            "avg_rating": round(avg_rating, 3),
            "avg_helpful_votes": round(avg_helpful, 3),
            "score": round(score, 2),
        })
    return results

if __name__ == "__main__":
    reviews = load_reviews("/mnt/user-data/uploads/npd_competitor_reviews.json")
    results = compute_scores(reviews)
    results_sorted = sorted(results, key=lambda x: x["score"], reverse=True)

    print(f"{'Rank':<5}{'Category':<28}{'Freq':<7}{'AvgRating':<11}{'AvgHelpful':<12}{'Score'}")
    for i, r in enumerate(results_sorted, 1):
        marker = " <-- TOP 5" if i <= 5 else ""
        print(f"{i:<5}{r['category']:<28}{r['frequency']:<7}{r['avg_rating']:<11}{r['avg_helpful_votes']:<12}{r['score']}{marker}")

    top5_sum = sum(r["score"] for r in results_sorted[:5])
    print()
    print(f"SUM OF TOP 5 SCORES: {top5_sum:.2f}")
