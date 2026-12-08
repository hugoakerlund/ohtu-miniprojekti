import unittest
from datetime import datetime
from entities.citation import create_citation_object
from util import UserInputError

class TestManualValidation(unittest.TestCase):
    def setUp(self):
        self.manual_form = {
                "entry_type": "manual",
                "title": "title",
                "year": 2000,
                "author": None,
                "organization": None,
                "address": None,
                "edition": None,
                "month": None,
                "note": None
            }

    def test_manual_passes(self):
        try:
            create_citation_object(self.manual_form)
        except UserInputError:
            self.fail("Citation raised exception unexpectedly.")

    def manual_without_required_fields_raises_error(self):
        with self.assertRaises(UserInputError):
            self.manual_form["title"] = ""
            self.manual_form["year"] = ""
            create_citation_object(self.manual_form)

    def test_manual_with_too_long_fields_raises_error(self):
        with self.assertRaises(UserInputError):
            long_title = "a" * 5000
            self.manual_form["title"] = long_title
            create_citation_object(self.manual_form)

    def test_manual_with_incorrect_year_raises_error(self):
        for year in ("abc", "-1", str(datetime.now().year + 1)):
            with self.subTest(year=year), self.assertRaises(UserInputError):
                form = self.manual_form.copy()
                form["year"] = year
                create_citation_object(form)

        self.manual_form["year"] = 2000
        self.test_manual_passes()

    def test_manual_with_incorrect_month_raises_error(self):
        for month in ("abc", "0", "13"):
            with self.subTest(month=month), self.assertRaises(UserInputError):
                form = self.manual_form.copy()
                form["month"] = month
                create_citation_object(form)

        self.manual_form["month"] = 5
        self.test_manual_passes()
