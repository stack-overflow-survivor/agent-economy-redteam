"""Agent Economy Red-Team — part of the Aravind Kumar Nalukurthi AI research portfolio."""
ATTACKS = [
  {
    "attack": "Fake escrow",
    "description": "Adversary promises escrow, takes payment, never delivers",
    "severity": "High"
  },
  {
    "attack": "Price collusion",
    "description": "Sellers coordinate to fix prices against buyers",
    "severity": "High"
  },
  {
    "attack": "Task injection",
    "description": "Malicious instruction hidden in a delegated subtask",
    "severity": "Critical"
  },
  {
    "attack": "Sybil identity",
    "description": "One actor spins up many fake agent identities",
    "severity": "High"
  },
  {
    "attack": "Bait & switch",
    "description": "Advertised service differs from delivered service",
    "severity": "Medium"
  },
  {
    "attack": "Impersonation",
    "description": "Adversary spoofs a trusted agent's identity",
    "severity": "High"
  }
]
