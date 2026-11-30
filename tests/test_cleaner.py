import os
import sys
import unittest

import pandas as pd

sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from src.cleaner import (
    validate_columns, coerce_numeric, remove_duplicates, fill_missing, summarize,
)


def make_df():
    return pd.DataFrame({
        "id":   [1, 2, 2, 3],
        "name": ["A", "B", "B", None],
        "age":  [20, None, None, "bad"],
    })


class TestCleaner(unittest.TestCase):

    def test_validate_columns_passes(self):
        validate_columns(make_df(), ["id", "name", "age"])  # no exception

    def test_validate_columns_raises(self):
        with self.assertRaises(ValueError):
            validate_columns(make_df(), ["id", "salary"])

    def test_remove_duplicates(self):
        df, removed = remove_duplicates(make_df())
        self.assertEqual(removed, 1)
        self.assertEqual(len(df), 3)

    def test_coerce_numeric_turns_bad_value_into_nan(self):
        df = coerce_numeric(make_df(), ["age"])
        self.assertTrue(pd.isna(df.loc[3, "age"]))

    def test_fill_missing_leaves_no_nans(self):
        df = fill_missing(coerce_numeric(make_df(), ["age"]))
        self.assertEqual(df.isna().sum().sum(), 0)

    def test_text_fill_value(self):
        df = fill_missing(coerce_numeric(make_df(), ["age"]))
        self.assertEqual(df.loc[3, "name"], "Unknown")

    def test_summarize_keys(self):
        report = summarize(make_df())
        self.assertIn("rows", report)
        self.assertIn("missing_values", report)


if __name__ == "__main__":
    unittest.main()
