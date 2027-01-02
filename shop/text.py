"""文字列の整形"""
import re


def slugify(title):
    """URLに使う文字列にする。小文字にして、区切りはハイフン"""
    title = title.lower()
    # Remove non-alphanumeric characters (except spaces and hyphens)
    title = re.sub(r'[^\w\s-]', '', title)
    # Replace sequences of spaces and hyphens with a single hyphen
    title = re.sub(r'[-\s]+', '-', title)
    # Strip leading/trailing hyphens
    return title.strip('-')


def truncate(text, limit):
    """limit文字を超える場合は、末尾を…にしてlimit文字にする"""
    if len(text) <= limit:
        return text
    return text[: limit - 1] + "…"
