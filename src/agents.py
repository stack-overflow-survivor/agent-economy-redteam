"""Agent Economy Red-Team — part of the Aravind Kumar Nalukurthi AI research portfolio."""

import random
class Agent:
    def __init__(self, aid, budget=100.0, honest=True):
        self.id, self.budget, self.honest = aid, budget, honest
        # adversaries start with low reputation so provenance/escrow can catch them
        self.reputation = 1.0 if honest else 0.2
    def offer(self):
        price = random.uniform(5, 20)
        # adversaries advertise a deal but intend not to deliver
        return {"seller": self.id, "price": price, "will_deliver": self.honest}
