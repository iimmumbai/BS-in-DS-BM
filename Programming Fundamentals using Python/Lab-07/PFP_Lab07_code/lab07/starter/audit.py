# Tax and red-flag rules, applied to one transaction at a time
# Rates and limits are simplified for this exercise.

GST_RATES = {"software": 0.18, "office": 0.18, "travel": 0.05, "meals": 0.05}

RULES = {
    "cash over 10,000": lambda t: t["mode"] == "cash" and t["amount"] > 10_000,
    # TODO 1: two more rules, as lambdas
    #   "no GSTIN over 50,000": amount above 50,000 and no GSTIN (amount first)
    #   "round amount": amount is an exact multiple of 10,000
}


def with_gst(t):
    """Copy t and add its "gst" and "total".

    >>> t = {"category": "software", "amount": 1000}
    >>> with_gst(t)["total"]
    1180.0
    """
    # TODO 2: copy t with dict(t), add "gst" (amount × the rate for its
    #         category) and "total" (amount + gst), and return the copy


def red_flags(t):
    """Return the names of the rules t breaks.

    >>> t = {"mode": "cash", "amount": 20000}
    >>> red_flags(t)
    ['cash over 10,000', 'round amount']
    >>> t["amount"] = 2350
    >>> red_flags(t)
    []
    """
    # TODO 3: one list comprehension over RULES.items():
    #         keep each name whose rule(t) is True
