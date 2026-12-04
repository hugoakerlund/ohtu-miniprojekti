import unittest
from unittest.mock import patch

from app import app as flask_app
from entities.citation import create_citation_object


class TestDoiImportRoute(unittest.TestCase):
    def setUp(self):
        self.previous_testing = flask_app.config["TESTING"]
        self.previous_secret_key = flask_app.secret_key
        flask_app.config["TESTING"] = True
        flask_app.secret_key = "route-test-secret"
        self.client = flask_app.test_client()

    def tearDown(self):
        flask_app.config["TESTING"] = self.previous_testing
        flask_app.secret_key = self.previous_secret_key

    def test_import_prefills_form_and_saves_only_after_confirmation(self):
        imported = create_citation_object({
            "entry_type": "article",
            "author": "Ada Lovelace",
            "title": "Imported title",
            "journal": "Imported journal",
            "year": "2024",
        })

        with patch("app.get_entry_types", return_value=["article"]), \
             patch("app.import_doi_reference", return_value=imported), \
             patch("app.create_citation") as save_citation:
            response = self.client.post(
                "/doi_import", data={"doi": "10.1234/example"}
            )

            page = response.get_data(as_text=True)
            self.assertEqual(200, response.status_code)
            self.assertIn('value="10.1234/example"', page)
            self.assertIn('value="Imported title"', page)
            self.assertIn("Haluatko lisätä tämän viitteen tietokantaan?", page)
            self.assertIn('action="/create_citation"', page)
            save_citation.assert_not_called()

            response = self.client.post("/create_citation", data={
                "entry_type": "article",
                "author": "Ada Lovelace",
                "title": "Edited title",
                "journal": "Imported journal",
                "year": "2024",
            })

            self.assertEqual(302, response.status_code)
            save_citation.assert_called_once()
            self.assertEqual("Edited title", save_citation.call_args.args[0]["title"])

    def test_import_error_retains_doi_without_saving(self):
        with patch("app.get_entry_types", return_value=["article"]), \
             patch("app.import_doi_reference", side_effect=ValueError("DOI not found")), \
             patch("app.create_citation") as save_citation:
            response = self.client.post(
                "/doi_import", data={"doi": "10.1234/missing"}
            )

        page = response.get_data(as_text=True)
        self.assertEqual(200, response.status_code)
        self.assertIn("DOI not found", page)
        self.assertIn('value="10.1234/missing"', page)
        self.assertNotIn('action="/create_citation"', page)
        save_citation.assert_not_called()


if __name__ == "__main__":
    unittest.main()
