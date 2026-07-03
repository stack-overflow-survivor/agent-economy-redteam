"""Agent Economy Red-Team — part of the Aravind Kumar Nalukurthi AI research portfolio."""

import random
from agents import Agent
class Economy:
    """A market of agents that trade services and delegate subtasks."""
    def __init__(self, n=50, adversary_frac=0.2, seed=0):
        random.seed(seed)
        self.agents = [Agent(i, honest=(random.random() > adversary_frac)) for i in range(n)]
    def run_round(self, defense=None):
        results = []
        for buyer in self.agents:
            seller = random.choice(self.agents)
            deal = seller.offer()
            if defense: deal = defense(deal, seller)
            delivered = deal["will_deliver"] or deal.get("forced_deliver", False)
            results.append({"buyer": buyer.id, "seller": seller.id,
                            "scammed": (not delivered)})
        return results
