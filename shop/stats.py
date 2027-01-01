def average(values):
    """平均値"""
    if not values:
        return 0
    return sum(values) / len(values)
