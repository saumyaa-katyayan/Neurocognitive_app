# backend/utils/scoring_explanation.py

EXPLANATION = {
    1: "Level 1 — No cognitive impairment detected. Healthy cognitive functioning.",
    2: "Level 2 — Slight decline. Early mild cognitive changes; monitor trends.",
    3: "Level 3 — Mild impairment. Some difficulty with memory and attention.",
    4: "Level 4 — Moderate impairment. Noticeable difficulties in daily tasks.",
    5: "Level 5 — Severe impairment. Strong cognitive decline; clinical evaluation recommended."
}

def explain(level: int) -> str:
    return EXPLANATION.get(level, "No description available for this level.")
