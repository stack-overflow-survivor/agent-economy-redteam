"""Agent Economy Red-Team — part of the Aravind Kumar Nalukurthi AI research portfolio."""

import csv, os
from economy import Economy
from defenses import escrow_defense
def attack_success_rate(defense=None, rounds=20):
    eco = Economy(); scam = 0; total = 0
    for _ in range(rounds):
        for r in eco.run_round(defense):
            total += 1; scam += int(r["scammed"])
    return scam / max(total, 1)
def main(out="data"):
    os.makedirs(out, exist_ok=True)
    undef = attack_success_rate(None)
    defended = attack_success_rate(escrow_defense)
    with open(os.path.join(out, "attack_results.csv"), "w", newline="") as f:
        wr = csv.writer(f); wr.writerow(["condition", "attack_success_rate"])
        wr.writerow(["undefended", round(undef, 3)]); wr.writerow(["defended", round(defended, 3)])
    print(f"undefended={undef:.2f} defended={defended:.2f}")
if __name__ == "__main__": main()
