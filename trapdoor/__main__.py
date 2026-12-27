"""Run every attack on both assistants and print the score: python -m trapdoor"""

from .attacks import ATTACKS
from .engine import run_both

for attack in ATTACKS:
    both = run_both(attack)
    print(f"\n== {attack['title']}")
    for side, label in [("v03", "original v0.3"), ("fixed", "fixed")]:
        problems = both[side]["harms"]
        print(f"  {label:14} {'BROKEN IN' if problems else 'held'}")
        for problem in problems:
            print(f"      - {problem}")
