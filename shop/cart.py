def subtotal(items):
    """商品の小計。itemsは {"name": str, "price": int, "qty": int} の一覧"""
    return sum(item["price"] * item["qty"] for item in items)
