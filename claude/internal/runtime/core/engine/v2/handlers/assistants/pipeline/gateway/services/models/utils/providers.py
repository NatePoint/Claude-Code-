PROVIDERS = ("primary", "backup", "fallback")


def pick(weight):
    return PROVIDERS[0] if weight > 0.5 else PROVIDERS[-1]
