"""買い物かごの計算"""


def calculate_item_cost(item):
    """
    商品の単価に基づくコストを計算する。
    3個以上購入した場合、価格は1個分になる。
    """
    if item["qty"] >= 3:
        return item["price"]
    return item["price"] * item["qty"]


def subtotal(items):
    """商品の小計。itemsは {"name": str, "price": int, "qty": int} の一覧"""
    return sum(calculate_item_cost(item) for item in items)


def total(items, discount=0):
    """小計から割引額を引いた支払額。0未満にはしない"""
    return max(subtotal(items) - discount, 0)
