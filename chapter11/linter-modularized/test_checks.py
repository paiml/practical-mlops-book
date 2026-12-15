import unittest

import pandas as pd

from csv_linter.checks import arabic_bidi_and_digit_anomalies


class AnomalyTests(unittest.TestCase):
    def test_arabic_letter_mark_in_a_cell(self):
        frame = pd.DataFrame({'amount': ['\u061c', 'plain', 7]})
        result = arabic_bidi_and_digit_anomalies(frame)
        self.assertEqual(result['bidi_cells'], [(0, 'amount', '\u061c')])

    def test_bidi_header_without_any_rows(self):
        header = '\u202eamount'
        result = arabic_bidi_and_digit_anomalies(pd.DataFrame(columns=[header, 1]))
        self.assertEqual(result['bidi_headers'], [header])
        self.assertEqual(result['bidi_cells'], [])

    def test_header_normalization_preserves_whitespace(self):
        frame = pd.DataFrame(columns=[' amount ', 'cafe\u0301', 'س\u0640عر'])
        result = arabic_bidi_and_digit_anomalies(frame)
        self.assertEqual(result['unnormalized_headers'], [('cafe\u0301', 'café'), ('س\u0640عر', 'سعر')])

    def test_eastern_digits_in_headers_without_rows(self):
        frame = pd.DataFrame(columns=['سنة١', 'سال۲', 'year3', 4])
        result = arabic_bidi_and_digit_anomalies(frame)
        self.assertEqual(result['eastern_digit_headers'], ['سنة١', 'سال۲'])
        self.assertEqual(result['eastern_digit_cells'], [])

    def test_eastern_digits_still_reported(self):
        frame = pd.DataFrame({'amount': ['١', '۲', '3']})
        result = arabic_bidi_and_digit_anomalies(frame)
        self.assertEqual(result['eastern_digit_cells'], [(0, 'amount', '١'), (1, 'amount', '۲')])
