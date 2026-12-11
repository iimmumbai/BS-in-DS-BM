# The audit pipeline: add tax, find red flags, summarise
from transactions import TRANSACTIONS
from audit import with_gst, red_flags

checked = [with_gst(t) for t in TRANSACTIONS]
flagged = [t for t in checked if red_flags(t)]
gst_total = sum(t["gst"] for t in checked)
biggest = sorted(checked, key=lambda t: t["total"], reverse=True)[:3]

print(f"GST to claim: ₹{gst_total:,.0f}")
print("Largest:", [t["id"] for t in biggest])
print(f"{len(flagged)} of {len(checked)} need a second look:")
for t in flagged:
    print(f"  {t['id']} {t['vendor']:<14} {', '.join(red_flags(t))}")
