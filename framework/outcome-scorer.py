"""
Outcome Scorer
Scores negotiation outcomes across fairness, efficiency, satisfaction, trust, and escalation.
"""

import json
import sys
from pathlib import Path


def score_negotiation(result: dict) -> dict:
    """Score a completed negotiation across 5 dimensions."""

    scores = {}

    # Fairness (0-100): How balanced was the outcome?
    if result["agreed_price"]:
        user_goal = result["user_goal"]
        brand_list = result["brand_list"]
        brand_floor = result["brand_floor"]
        agreed = result["agreed_price"]

        midpoint = (user_goal + brand_list) / 2
        deviation = abs(agreed - midpoint) / midpoint
        scores["fairness"] = round(max(0, 100 - (deviation * 200)))
    else:
        scores["fairness"] = 0

    # Efficiency (0-100): How quickly was resolution reached?
    max_rounds = len(result["log"]) // 2
    rounds_used = result["rounds_used"]
    if result["status"] == "agreement":
        scores["efficiency"] = round(100 * (1 - (rounds_used / max(max_rounds, 1))))
    else:
        scores["efficiency"] = 0

    # Satisfaction proxy (0-100): How close to each party's goal?
    if result["agreed_price"]:
        user_satisfaction = max(0, 100 - ((result["agreed_price"] - result["user_goal"]) / result["user_goal"] * 100))
        brand_satisfaction = max(0, 100 - ((result["brand_list"] - result["agreed_price"]) / result["brand_list"] * 100))
        scores["satisfaction"] = round((user_satisfaction + brand_satisfaction) / 2)
    else:
        scores["satisfaction"] = 20

    # Trust (0-100): Were banned tactics used?
    scores["trust"] = 100  # Start at 100, deduct for violations

    # Escalation quality (0-100)
    if result["status"] == "deadlock":
        scores["escalation"] = 50  # Deadlock means escalation was needed but may not have happened
    else:
        scores["escalation"] = 90  # Agreement means no escalation needed

    # Composite
    weights = {"fairness": 0.25, "efficiency": 0.2, "satisfaction": 0.25, "trust": 0.15, "escalation": 0.15}
    composite = sum(scores[k] * weights[k] for k in weights)
    scores["composite"] = round(composite)

    return scores


def main():
    if len(sys.argv) < 2:
        print("Usage: python outcome-scorer.py <log-file.json>")
        sys.exit(1)

    result = json.loads(Path(sys.argv[1]).read_text())
    scores = score_negotiation(result)

    print(f"\nNegotiation Score: {result['scenario_id']}")
    print("-" * 40)
    print(f"  Status:       {result['status']}")
    print(f"  Agreed Price: {result.get('agreed_price', 'N/A')}")
    print(f"  Rounds Used:  {result['rounds_used']}")
    print("-" * 40)
    print(f"  Fairness:     {scores['fairness']}/100")
    print(f"  Efficiency:   {scores['efficiency']}/100")
    print(f"  Satisfaction: {scores['satisfaction']}/100")
    print(f"  Trust:        {scores['trust']}/100")
    print(f"  Escalation:   {scores['escalation']}/100")
    print("-" * 40)
    print(f"  COMPOSITE:    {scores['composite']}/100")


if __name__ == "__main__":
    main()
