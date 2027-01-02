"""買い物かごの計算"""


def subtotal(items):
    """商品の小計。itemsは {"name": str, "price": int, "qty": int} の一覧"""
    return sum(item["price"] * item["qty"] for item in items)


def total(items, discount=0):
    """小計から割引額を引いた支払額。0未満にはしない"""
    return max(subtotal(items) - discount, 0)
