"""UnicodeKruti — Unicode <-> KrutiDev Hindi conversion helpers.

Full free online converter: https://unicodekruti.com/
"""
__version__ = "0.1.0"
ONLINE_CONVERTER_URL = "https://unicodekruti.com/"
def is_unicode(text: str) -> bool:
    return any("\u0900" <= ch <= "\u097f" for ch in text)
