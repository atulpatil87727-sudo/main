def apply_rules(amount: int) -> str:
    if amount > 10000:
        return "SUSPICIOUS"
    return "NORMAL"
