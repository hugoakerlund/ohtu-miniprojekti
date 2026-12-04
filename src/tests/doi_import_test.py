import unittest
from unittest.mock import patch

from doi_import import import_doi_reference
from entities.citation import Article
from util import UserInputError


class TestDoiImport(unittest.TestCase):
    @patch("doi_import._fetch_crossref_record")
    def test_import_returns_article_citation_from_crossref_metadata(self, fetch_record):
        fetch_record.return_value = {
            "type": "journal-article",
            "author": [
                {"given": "Ada", "family": "Lovelace"},
                {"given": "Grace", "family": "Hopper"},
            ],
            "title": ["A title"],
            "container-title": ["A journal"],
            "published-print": {"date-parts": [[2024]]},
            "volume": "12",
            "issue": "3",
            "page": "10-20",
        }

        citation = import_doi_reference("10.1234/example")

        self.assertIsInstance(citation, Article)
        self.assertEqual({
            "author": "Ada Lovelace and Grace Hopper",
            "title": "A title",
            "journal": "A journal",
            "year": "2024",
            "volume": "12",
            "number": "3",
            "pages": "10--20",
            "month": "",
            "note": "",
            "annote": "",
            "editor": "",
            "series": "",
            "address": "",
            "organization": "",
            "publisher": "",
            "howpublished": "",
            "booktitle": "",
            "entry_type": "article",
        }, citation.get_fields())

    @patch("doi_import._fetch_crossref_record")
    def test_import_infers_book_citation(self, fetch_record):
        fetch_record.return_value = {
            "type": "book",
            "author": [{"given": "Ada", "family": "Lovelace"}],
            "editor": [{"given": "Grace", "family": "Hopper"}],
            "title": ["A book"],
            "publisher": "A publisher",
            "created": {"date-parts": [[2024]]},
        }

        citation = import_doi_reference("10.1234/example")

        self.assertEqual("book", citation.get_fields()["entry_type"])
        self.assertEqual("A publisher", citation.get_fields()["publisher"])

    @patch("doi_import._fetch_crossref_record")
    def test_import_infers_inproceedings_citation(self, fetch_record):
        fetch_record.return_value = {
            "type": "proceedings-article",
            "author": [{"given": "Ada", "family": "Lovelace"}],
            "title": ["A paper"],
            "container-title": ["A conference"],
            "created": {"date-parts": [[2024]]},
        }

        citation = import_doi_reference("10.1234/example")

        self.assertEqual("inproceedings", citation.get_fields()["entry_type"])
        self.assertEqual("A conference", citation.get_fields()["booktitle"])

    @patch("doi_import._fetch_crossref_record")
    def test_import_rejects_unsupported_crossref_type(self, fetch_record):
        fetch_record.return_value = {"type": "dataset"}

        with self.assertRaisesRegex(ValueError, "Unsupported Crossref work type"):
            import_doi_reference("10.1234/example")

    @patch("doi_import._fetch_crossref_record")
    def test_import_rejects_missing_required_numeric_year(self, fetch_record):
        fetch_record.return_value = {
            "type": "journal-article",
            "author": [{"given": "Ada", "family": "Lovelace"}],
            "title": ["A title"],
            "container-title": ["A journal"],
        }

        with self.assertRaisesRegex(UserInputError, "year"):
            import_doi_reference("10.1234/example")

    @patch("doi_import._fetch_crossref_record")
    def test_import_omits_non_numeric_optional_issue(self, fetch_record):
        fetch_record.return_value = {
            "type": "journal-article",
            "author": [{"given": "Ada", "family": "Lovelace"}],
            "title": ["A title"],
            "container-title": ["A journal"],
            "published-print": {"date-parts": [[2024]]},
            "issue": "1-3",
        }

        citation = import_doi_reference("10.1234/example")

        self.assertEqual("", citation.get_fields()["number"])


if __name__ == "__main__":
    unittest.main()
