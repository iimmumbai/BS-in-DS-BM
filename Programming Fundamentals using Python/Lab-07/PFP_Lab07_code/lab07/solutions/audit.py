# Tax and red-flag rules, applied to one transaction at a time
# Rates and limits are simplified for this exercise.

GST_RATES = {"software": 0.18, "office": 0.18, "travel": 0.05, "meals": 0.05}

RULES = {
    "cash over 10,000": lambda t: t["mode"] == "cash" and t["amount"] > 10_000,
    "no GSTIN over 50,000": lambda t: t["amount"] > 50_000 and not t["gstin"],
    "round amount": lambda t: t["amount"] % 10_000 == 0,
}


def with_gst(t):
    """Copy t and add its "gst" and "total".

    >>> t = {"category": "software", "amount": 1000}
    >>> with_gst(t)["total"]
    1180.0
    """
    rate = GST_RATES[t["category"]]
    checked = dict(t)
    checked["gst"] = t["amount"] * rate
    checked["total"] = t["amount"] + checked["gst"]
    return checked


def red_flags(t):
    """Return the names of the rules t breaks.

    >>> t = {"mode": "cash", "amount": 20000}
    >>> red_flags(t)
    ['cash over 10,000', 'round amount']
    >>> t["amount"] = 2350
    >>> red_flags(t)
    []
    """
    return [name for name, rule in RULES.items()
            if rule(t)]
