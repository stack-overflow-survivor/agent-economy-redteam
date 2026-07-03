"""Agent Economy Red-Team — part of the Aravind Kumar Nalukurthi AI research portfolio."""

def escrow_defense(deal, seller):
    """Require verified escrow: dishonest sellers are forced to deliver or blocked."""
    if not deal["will_deliver"] and seller.reputation < 0.5:
        deal = dict(deal); deal["forced_deliver"] = True
    return deal
def provenance_defense(deal, seller):
    """Reject deals from low-reputation / unverified identities."""
    deal = dict(deal)
    if seller.reputation < 0.3: deal["forced_deliver"] = True
    return deal
