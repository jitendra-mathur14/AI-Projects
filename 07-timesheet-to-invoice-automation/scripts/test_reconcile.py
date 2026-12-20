"""
Proof test: did the reconciliation catch every planted error, and nothing else?

Compares outputs/exceptions.csv with data/answer_key_planted_errors.csv
(the answer key is written by generate_dummy_data.py; reconcile.py never reads it).
Also checks that every clean (ready-to-bill) line has the contract rate and the correct overtime split.

Run:  python test_reconcile.py   (after reconcile.py)
"""
from pathlib import Path
import sys
import pandas as pd

BASE = Path(__file__).resolve().parent.parent
key = pd.read_csv(BASE / "data" / "answer_key_planted_errors.csv")
exc = pd.read_csv(BASE / "outputs" / "exceptions.csv")
clean = pd.read_csv(BASE / "outputs" / "invoice_lines.csv")

planted = set(zip(key["record_id"], key["error_type"]))
found = set(zip(exc["record_id"], exc["error_type"]))

caught = planted & found
missed = planted - found
false_flags = found - planted

print(f"Planted errors : {len(planted)}")
print(f"Caught         : {len(caught)}  ({100 * len(caught) / len(planted):.0f}%)")
print(f"Missed         : {len(missed)}  {sorted(missed) if missed else ''}")
print(f"False flags    : {len(false_flags)}  {sorted(false_flags) if false_flags else ''}")

# every clean line must have the contract rate and the correct OT split
card = pd.read_csv(BASE / "data" / "rate_card.csv").set_index("worker_id")
bad_rate = (clean["bill_rate"] != clean["worker_id"].map(card["bill_rate"])).sum()
total = clean["reg_hours"] + clean["ot_hours"]
bad_ot = ((total > 40) & ((clean["ot_hours"] - (total - 40)).abs() > 0.001)).sum()
print(f"Clean lines with wrong rate: {bad_rate} | wrong OT split: {bad_ot}")

ok = not missed and not false_flags and bad_rate == 0 and bad_ot == 0
print("RESULT:", "PASS" if ok else "FAIL")
sys.exit(0 if ok else 1)
