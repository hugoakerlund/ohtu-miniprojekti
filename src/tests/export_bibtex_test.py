import unittest
from entities.citation import create_citation_object
from export import write_to_file, export_citations

class TestBibtexExport(unittest.TestCase):
    def setUp(self):
        self.export_path = "/tmp/flask-exports/test-output.bib"

    def test_file_is_created_with_correct_contents(self):
        expected = ('@article{authortitle05,\n'
                     '  author  = {author},\n'
                     '  title   = {title},\n'
                     '  journal = {journal},\n'
                     '  year    = {2005}\n'
                     '}')
        write_to_file(self.export_path, expected)
        contents = open(self.export_path, "r").read()
        self.assertEqual(expected, contents)

    def test_multiple_citations_are_exported_in_correct_format(self):
        article_form = {
                "entry_type": "article",
                "author": "author",
                "title": "title",
                "journal": "journal",
                "year": "2005",
                "volume": None,
                "number": None,
                "pages": None,
                "month": None,
                "note": None,
                "annote": None
            }

        book_form = {
                "entry_type": "book",
                "author": "author",
                "editor": "editor",
                "title": "title",
                "publisher": "publisher",
                "year": "1900",
                "volume": None,
                "number": None,
                "pages": None,
                "month": None,
                "note": None,
            }

        inproceedings_form = {
                "entry_type": "inproceedings",
                "author": "author",
                "title": "title",
                "booktitle": "booktitle",
                "year": "1900",
                "editor": None,
                "volume": None,
                "number": None,
                "series": None,
                "pages": None,
                "month": None,
                "address": None,
                "organization": None,
                "publisher": None,
                "note": None,
                "annote": None
            }

        expected = ('@article{authortitle05,\n'
                     '  author  = {author},\n'
                     '  title   = {title},\n'
                     '  journal = {journal},\n'
                     '  year    = {2005}\n'
                     '}\n\n'
                     '@book{authortitle00,\n'
                     '  author    = {author},\n'
                     '  title     = {title},\n'
                     '  year      = {1900},\n'
                     '  editor    = {editor},\n'
                     '  publisher = {publisher}\n'
                     '}\n\n'
                     '@inproceedings{authortitle00,\n'
                     '  author    = {author},\n'
                     '  title     = {title},\n'
                     '  year      = {1900},\n'
                     '  booktitle = {booktitle}\n'
                     '}\n')

        article = create_citation_object(article_form)
        book = create_citation_object(book_form)
        inproceedings = create_citation_object(inproceedings_form)
        export_citations([article, book, inproceedings], self.export_path)
        contents = open(self.export_path, "r").read()
        self.assertEqual(expected, contents)

