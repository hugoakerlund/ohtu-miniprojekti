import unittest
from unittest.mock import patch, call
from repositories.citation_repository import update_citation, ALL_FIELDS


class TestCitationRepository(unittest.TestCase):
    def setUp(self):
        self.form = {field: f"value_{field}" for field in ALL_FIELDS}
        self.citation_id = "7"

    @patch("repositories.citation_repository.db.session")
    def test_update_citation_updates_fields_for_id(self, session):
        update_citation(self.form, self.citation_id)

        session.execute.assert_called_once()
        sql = str(session.execute.call_args.args[0])
        params = session.execute.call_args.args[1]

        self.assertIn("UPDATE citations", sql)
        self.assertIn("WHERE id = :id", sql)
        for field in ALL_FIELDS:
            self.assertIn(f"{field} = :{field}", sql)
            self.assertEqual(self.form[field], params[field])
        self.assertEqual(self.citation_id, params["id"])
        session.commit.assert_called_once()

    @patch("repositories.citation_repository.db.session")
    def test_update_citation_does_not_add_id_to_original_form(self, session):
        form = dict(self.form)

        update_citation(form, self.citation_id)

        self.assertNotIn("id", form)
