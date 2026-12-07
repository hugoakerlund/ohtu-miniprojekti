from util import UserInputError
from entities.citation_validator import CitationValidator

def create_citation_object(form):
    entry_types = {
            "article": Article,
            "book": Book,
            "inproceedings": Inproceedings,
            "misc": Misc,
            "manual": Manual,
            }
    if not form["entry_type"] or not form["entry_type"] in entry_types:
        raise UserInputError("Virheellinen viitemerkintätyyppi.")
    return entry_types[form["entry_type"]](form)


class Citation:
    def __init__(self, form):
        self._required_fields = None
        self._optional_fields = None
        self._entry_type = None
        self._set_fields()
        self._validator = CitationValidator(self._required_fields, self._optional_fields)
        self._validator.validate(form)

    def _set_fields(self):
        pass

    def generate_bibtex(self):
        fields = self.get_fields()
        cite_key = self._generate_citekey(fields)
        first_line = "@" + fields["entry_type"] + "{" + cite_key + ",\n"
        last_line = "\n}"
        indent = "  "

        lines = [
            (str(key), value)
            for key, value in fields.items()
            if key != "entry_type" and value
        ]

        key_width = max((len(key) for key, _ in lines), default=0)

        formatted_lines = [
                f"{indent}{key:<{key_width}} = " + "{" + value + "}"
                for key, value in lines
        ]

        joined_lines = ",\n".join(formatted_lines)
        return  first_line + joined_lines + last_line

    def _generate_citekey(self, fields):
        author = fields["author"].strip().split(' ')[-1].lower()
        keyword = fields["title"].strip().split(' ')[-1].lower()
        year = fields["year"]
        if len(year) >= 2:
            year = year[-2:]
        return author + keyword + year


    def get_fields(self):
        fields = self._validator.get_validated_fields()
        fields["entry_type"] = self._entry_type
        return fields





class Article(Citation):
    def _set_fields(self):
        self._required_fields = ["author", "title", "journal", "year"]
        self._optional_fields = ["volume", "number", "pages", "month", "note", "annote"]
        self._entry_type = "article"


class Book(Citation):
    def _set_fields(self):
        self._required_fields = ["author", "editor", "title", "publisher", "year"]
        self._optional_fields = ["volume", "number", "pages", "month", "note"]
        self._entry_type = "book"


class Inproceedings(Citation):
    def _set_fields(self):
        self._required_fields = ["author", "title", "booktitle", "year"]
        self._optional_fields = ["editor", "volume", "number", "series",
                                 "pages", "month", "address", "organization",
                                 "publisher", "note", "annote"]
        self._entry_type = "inproceedings"

class Misc(Citation):
    def _set_fields(self):
        self._required_fields = ["title"]
        self._optional_fields = ["author", "howpublished", 
                                 "month", "year", "note", "key"]
        self._entry_type = "misc"

class Manual(Citation):
    def _set_fields(self):
        self._required_fields = ["title", "year"]
        self._optional_fields = ["author", "organization", "address", 
                                 "edition", "month", "note"]
        self._entry_type = "manual"
