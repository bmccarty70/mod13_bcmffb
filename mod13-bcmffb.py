import unittest
from validation_functions import (
    validate_symbol,
    validate_chart_type,
    validate_time_series,
    validate_date
)

class TestProject3Inputs(unittest.TestCase):

    def test_valid_symbol(self):
        self.assertTrue(validate_symbol("A"))
        self.assertTrue(validate_symbol("TSLA"))
        self.assertTrue(validate_symbol("ABCDEF"))
        self.assertTrue(validate_symbol("ABCDEFG"))

    def test_invalid_symbol(self):
        self.assertFalse(validate_symbol(""))
        self.assertFalse(validate_symbol("TOOLONGSYMBOL"))
        self.assertFalse(validate_symbol("A1B2C"))
        self.assertFalse(validate_symbol("abc"))
        self.assertFalse(validate_symbol("$$$"))

    def test_valid_chart_type(self):
        self.assertTrue(validate_chart_type("1"))
        self.assertTrue(validate_chart_type("2"))

    def test_invalid_chart_type(self):
        self.assertFalse(validate_chart_type(""))
        self.assertFalse(validate_chart_type("0"))
        self.assertFalse(validate_chart_type("3"))
        self.assertFalse(validate_chart_type("x"))

    def test_valid_time_series(self):
        for v in ("1", "2", "3", "4"):
            self.assertTrue(validate_time_series(v))

    def test_invalid_time_series(self):
        self.assertFalse(validate_time_series("0"))
        self.assertFalse(validate_time_series("5"))
        self.assertFalse(validate_time_series("x"))
        self.assertFalse(validate_time_series(""))

    def test_valid_date(self):
        self.assertTrue(validate_date("2023-01-01"))
        self.assertTrue(validate_date("1999-12-31"))

    def test_invalid_date(self):
        self.assertFalse(validate_date("2023-13-01"))  
        self.assertFalse(validate_date("2023-00-10"))   
        self.assertFalse(validate_date("2023-02-30"))   
        self.assertFalse(validate_date("abcd-ef-gh"))
        self.assertFalse(validate_date(""))
        self.assertFalse(validate_date("2023/01/01")) 


if __name__ == "__main__":
    unittest.main()
