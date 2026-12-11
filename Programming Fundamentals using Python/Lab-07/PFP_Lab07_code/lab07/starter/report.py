# The audit pipeline: add tax, find red flags, summarise
from transactions import TRANSACTIONS
from audit import with_gst, red_flags

# TODO 4: checked  = every transaction passed through with_gst (a comprehension)
# TODO 5: flagged  = the checked transactions with at least one red flag
# TODO 6: gst_total = the sum of the "gst" values
# TODO 7: biggest  = the 3 largest by "total" (sorted, key=lambda, reverse=True)
# TODO 8: print the report: GST to claim, the 3 largest ids, then each flagged
#         transaction with its id, vendor and red flags
