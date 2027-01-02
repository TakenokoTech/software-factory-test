"""買い物かごの計算"""

def subtotal(items):
    """商品の小計。itemsは {"name": str, "price": int, "qty": int} の一覧"""
    return sum(item["price"] * item["qty"] for item in items)

def calculate_discount(items):
    """3個買うと1個分無料の割引額を計算する"""
    total_quantity = sum(item["qty"] for item in items)
    if total_quantity < 3:
        return 0
    
    # 割引額はリストの最初のアイテムの価格を基準とする
    base_price = items[0]["price"] if items else 0
    
    # 無料になるアイテムの数を計算
    num_free_items = total_quantity // 3
    
    return num_free_items * base_price

def total(items, discount=0):
    """小計から割引額を引いた支払額。0未満にはしない"""
    return max(subtotal(items) - discount, 0)

def get_final_price(items):
    """特別割引を適用した最終価格を計算する"""
    discount = calculate_discount(items)
    return total(items, discount)
