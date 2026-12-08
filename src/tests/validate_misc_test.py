import unittest
from datetime import datetime
from entities.citation import create_citation_object
from util import UserInputError

class TestMiscValidation(unittest.TestCase):
    def setUp(self):
        self.misc_form = {
                "entry_type": "misc",
                "title": "title",
                "author": None,
                "howpublished": None,
                "month": None,
                "year": None,
                "note": None,
                "key": None
            }
    
    def test_misc_passes(self):
        try:
            create_citation_object(self.misc_form)
        except UserInputError:
            self.fail("Citation raised exception unexpectedly.")

    def test_misc_without_required_fields_raises_error(self):
        with self.assertRaises(UserInputError):
            self.misc_form["title"] = ""
            create_citation_object(self.misc_form)

    def test_misc_with_too_long_fields_raises_error(self):
        with self.assertRaises(UserInputError):
            long_title = "a" * 5000
            self.misc_form["title"] = long_title
            create_citation_object(self.misc_form)

    def test_misc_with_incorrect_year_raises_error(self):
        for year in ("abc", "-1", str(datetime.now().year + 1)):
            with self.subTest(year=year), self.assertRaises(UserInputError):
                form = self.misc_form.copy()
                form["year"] = year
                create_citation_object(form)

        self.misc_form["year"] = 2000
        self.test_misc_passes()
        
    def test_misc_with_incorrect_month_raises_error(self):
        for month in ("abc", "0", "13"):
            with self.subTest(month=month), self.assertRaises(UserInputError):
                form = self.misc_form.copy()
                form["month"] = month
                create_citation_object(form)

        self.misc_form["month"] = 3
        self.test_misc_passes()
