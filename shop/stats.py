def average(values):
    """平均値"""
    if not values:
        return 0
    return sum(values) / len(values)
def average(values):
    """平均値"""
    if not values:
        return 0
    return sum(values) / len(values)

def largest(values):
    """大きい順に3件"""
    return sorted(values, reverse=True)[:3]
