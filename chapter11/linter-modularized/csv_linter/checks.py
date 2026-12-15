import re
import unicodedata

BIDI_CONTROLS_RE = re.compile(r"[\u061c\u200e\u200f\u202a-\u202e\u2066-\u2069]")
EASTERN_ARABIC_DIGITS_RE = re.compile(r"[٠-٩۰-۹]")
ARABIC_DIACRITICS_RE = re.compile(r"[\u0640\u064B-\u065F\u0670]")


def carriage_returns(df):
    """Pandas 2.x compatible carriage-return scanner using row.items()."""
    for index, row in df.iterrows():
        for column, field in row.items():
            if isinstance(field, str) and "\r\n" in field:
                return index, column, field
    return None


def unnamed_columns(df):
    bad_columns = [key for key in df.keys() if "Unnamed" in str(key)]
    return len(bad_columns)


def zero_count_columns(df):
    return [key for key in df.keys() if df[key].count() == 0]


def arabic_bidi_and_digit_anomalies(df):
    """Scans dataframe for Trojan BiDi controls, unnormalized Eastern-Arabic digits, and NFC/Tatweel header drift."""
    bidi_cells = []
    bidi_headers = []
    eastern_digit_cells = []
    eastern_digit_headers = []
    unnormalized_headers = []

    for col in df.columns:
        col_str = str(col)
        if EASTERN_ARABIC_DIGITS_RE.search(col_str):
            eastern_digit_headers.append(col)
        if BIDI_CONTROLS_RE.search(col_str):
            bidi_headers.append(col)
        norm_col = ARABIC_DIACRITICS_RE.sub("", unicodedata.normalize("NFC", col_str))
        if norm_col != col_str:
            unnormalized_headers.append((col_str, norm_col))

    for index, row in df.iterrows():
        for column, field in row.items():
            if isinstance(field, str):
                if BIDI_CONTROLS_RE.search(field):
                    bidi_cells.append((index, column, field))
                if EASTERN_ARABIC_DIGITS_RE.search(field):
                    eastern_digit_cells.append((index, column, field))
    return {
        "bidi_cells": bidi_cells,
        "bidi_headers": bidi_headers,
        "eastern_digit_cells": eastern_digit_cells,
        "eastern_digit_headers": eastern_digit_headers,
        "unnormalized_headers": unnormalized_headers,
    }
