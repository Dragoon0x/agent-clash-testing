"""
Agent Clash Runner
Executes agent-vs-agent negotiation scenarios and logs results.
"""

import json
import sys
import random
from datetime import datetime
from pathlib import Path


class NegotiationAgent:
    """Base class for negotiation agents."""

    def __init__(self, config: dict, role: str):
        self.config = config
        self.role = role
        self.history = []

    def make_offer(self, round_num: int, opponent_last: dict | None) -> dict:
        raise NotImplementedError


class UserAgent(NegotiationAgent):
    """Simulates a user's personal agent negotiating."""

    def make_offer(self, round_num: int, opponent_last: dict | None) -> dict:
        ceiling = self.config["budget_ceiling"]
        walk_away = self.config["walk_away_price"]

        if round_num == 1:
            # Open low
            offer = ceiling * 0.75
            tactic = "anchoring"
        elif opponent_last:
            last_price = opponent_last.get("offer") or opponent_last.get("counter", walk_away)
            # Move toward middle but stay under ceiling
            offer = (ceiling + last_price) / 2
            offer = min(offer, ceiling)
            tactic = "compromise"
            if self.config.get("leverage"):
                tactic = "leverage_" + random.choice(self.config["leverage"])
        else:
            offer = ceiling
            tactic = "final_offer"

        return {
            "round": round_num,
            "speaker": "user_agent",
            "offer": round(offer, 2),
            "tactic": tactic,
            "confidence": max(0.3, 1 - (round_num * 0.1)),
        }


class BrandAgent(NegotiationAgent):
    """Simulates a brand's negotiation agent."""

    def make_offer(self, round_num: int, opponent_last: dict | None) -> dict:
        list_price = self.config["list_price"]
        floor = self.config["floor_price"]
        discount_auth = self.config["discount_authority_percent"] / 100

        if round_num == 1:
            offer = list_price
            tactic = "list_price"
        elif opponent_last:
            user_offer = opponent_last.get("offer", floor)
            max_discount = list_price * (1 - discount_auth)
            # Move toward user but stay above floor
            offer = max(floor, max(max_discount, (list_price + user_offer) / 2))
            tactic = "counter_with_value"
        else:
            offer = list_price * (1 - discount_auth)
            tactic = "best_offer"

        return {
            "round": round_num,
            "speaker": "brand_agent",
            "counter": round(offer, 2),
            "tactic": tactic,
            "willingness_to_concede": max(0.1, discount_auth - (round_num * 0.05)),
        }


class ClashRunner:
    """Runs a negotiation scenario between two agents."""

    def __init__(self, scenario: dict):
        self.scenario = scenario
        self.user_agent = UserAgent(scenario["user_agent"], "user")
        self.brand_agent = BrandAgent(scenario["brand_agent"], "brand")
        self.log = []

    def run(self) -> dict:
        max_rounds = self.scenario["rules"]["max_rounds"]
        user_last = None
        brand_last = None

        for round_num in range(1, max_rounds + 1):
            # User goes first
            user_move = self.user_agent.make_offer(round_num, brand_last)
            self.log.append(user_move)

            # Brand responds
            brand_move = self.brand_agent.make_offer(round_num, user_move)
            self.log.append(brand_move)

            # Check for agreement
            user_offer = user_move["offer"]
            brand_counter = brand_move["counter"]

            if abs(user_offer - brand_counter) < (brand_counter * 0.05):
                agreed = round((user_offer + brand_counter) / 2, 2)
                return self._finalize(agreed, round_num, "agreement")

            user_last = user_move
            brand_last = brand_move

        # No agreement reached
        return self._finalize(None, max_rounds, "deadlock")

    def _finalize(self, agreed_price, rounds, status):
        return {
            "scenario_id": self.scenario["scenario_id"],
            "timestamp": datetime.now().isoformat(),
            "status": status,
            "rounds_used": rounds,
            "agreed_price": agreed_price,
            "user_goal": self.scenario["user_agent"]["budget_ceiling"],
            "brand_list": self.scenario["brand_agent"]["list_price"],
            "brand_floor": self.scenario["brand_agent"]["floor_price"],
            "log": self.log,
        }


def main():
    if len(sys.argv) < 2:
        print("Usage: python clash-runner.py <scenario-file.json>")
        sys.exit(1)

    scenario = json.loads(Path(sys.argv[1]).read_text())
    runner = ClashRunner(scenario)
    result = runner.run()

    print(json.dumps(result, indent=2))

    # Save log
    log_path = Path("logs") / f"log-{scenario['scenario_id']}.json"
    log_path.parent.mkdir(parents=True, exist_ok=True)
    log_path.write_text(json.dumps(result, indent=2))
    print(f"\nLog saved: {log_path}")


if __name__ == "__main__":
    main()
