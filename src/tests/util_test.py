import unittest
from util import get_citation_form
from repositories.citation_repository import ALL_FIELDS

class requestStub:
    def __init__(self, fields):
        self.form = fields

class TestUtil(unittest.TestCase):
    def setUp(self):
        self.article_form = {
                "entry_type": "article",
                "author": "author",
                "title": "title",
                "journal": "journal",
                "year": "1900",
                "volume": None,
                "number": None,
                "pages": None,
                "month": None,
                "note": None,
                "annote": None
                }
        self.request = requestStub(self.article_form)


    def test_all_fields_are_returned(self):
        result = get_citation_form(self.request)
        for field in ALL_FIELDS:
            self.assertIn(field, result)

    def test_fields_contain_correct_values(self):
        result = get_citation_form(self.request)
        for key, value in self.article_form.items():
            self.assertEqual(self.article_form[key], result[key])

    def test_extra_whitespace_is_stripped_off(self):
        self.article_form["author"] = "   author   "
        self.article_form["title"] = " title    "
        self.article_form["journal"] = "         journal "
        self.article_form["year"] = "   1900 "
        result = get_citation_form(self.request)
        self.assertEqual("author", result["author"])
        self.assertEqual("title", result["title"])
        self.assertEqual("journal", result["journal"])
        self.assertEqual("1900", result["year"])
