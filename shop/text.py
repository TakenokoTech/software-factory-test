"""文字列の整形"""
import re


def slugify(title):
    """URLに使う文字列にする。小文字にして、区切りはハイフン"""
    # Replace sequences of whitespace with a single hyphen, then clean up multiple hyphens
    s = re.sub(r'\s+', '-', title.lower())
    s = re.sub(r'-+', '-', s).strip('-')
    return s


def truncate(text, limit):
    """limit文字を超える場合は、末尾を…にしてlimit文字にする"""
    if len(text) <= limit:
        return text
    return text[: limit - 1] + "…"
