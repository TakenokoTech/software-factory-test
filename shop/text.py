"""文字列の整形"""
import re


def slugify(title):
    """URLに使う文字列にする。小文字にして、区切りはハイフン"""
    # 1. 小文字化
    title = title.lower()
    # 2. URLに使えない文字（スペース以外）をスペースに置換
    title = re.sub(r'[^\w\s-]', ' ', title)
    # 3. スペースとハイフンの連続を単一のハイフンに置換
    title = re.sub(r'[-\s]+', '-', title)
    # 4. 前後のハイフンを削除
    return title.strip('-')


def truncate(text, limit):
    """limit文字を超える場合は、末尾を…にしてlimit文字にする"""
    if len(text) <= limit:
        return text
    return text[: limit - 1] + "…"
