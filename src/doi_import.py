""" Import doi data over net from Crossref and convert it to a Citation. Does
not support classes not supported by Citation class."""

import json
import re

from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

from entities.citation import Citation, create_citation_object

# NOTE: These need to be updated if more citation type support is wanted
CROSSREF_ENTRY_TYPES = {
    "journal-article": "article",
    "book": "book",
    "proceedings-article": "inproceedings",
    "misc": "misc",
    "manual": "manual"
}

def import_doi_citation(doi: str) -> Citation:
    normalized_doi = _normalize_doi(doi)
    record = _fetch_crossref_record(normalized_doi)
    return _citation_from_record(record)

def _normalize_doi(doi: str) -> str:
    normalized_doi = re.sub(
        r"^https?://(?:dx\.)?doi\.org/", "", doi.strip(), flags=re.IGNORECASE
    )
    if not normalized_doi or not re.match(r"^10\.\d{4,9}/\S+$", normalized_doi):
        raise ValueError("Virheellinen DOI-tunniste.")
    return normalized_doi

def _fetch_crossref_record(doi: str) -> dict[str, Any]:
    request = Request(
        "https://api.crossref.org/works/" + quote(doi, safe="/"),
        headers={"User-Agent": "miniprojekti DOI citation importer/1.3"},
    )
    try:
        with urlopen(request, timeout=15) as response:
            return json.loads(response.read().decode("utf-8"))["message"]
    except (HTTPError, URLError, TimeoutError, json.JSONDecodeError, KeyError) as exc:
        _raise_crossref_error(exc, doi)
    return None

def _raise_crossref_error(exc: Exception, doi: str):
    if isinstance(exc, HTTPError):
        if exc.code == 404:
            raise ValueError(f"DOI-tunnistetta ei löytynyt: {doi}.") from exc
        raise RuntimeError(f"Crossref pyyntö epäonnistui (HTTP {exc.code}).") from exc
    if isinstance(exc, (URLError, TimeoutError)):
        raise RuntimeError("DOI-tunnisteen metatietojen noutaminen epäonnistui.") from exc
    raise RuntimeError("Crossref palautti virheelliset metatiedot DOI-tunnisteelle.") from exc

def _citation_from_record(record: dict[str, Any]) -> Citation:
    getters = {
            "entry_type" : _get_entry_type,
            "author": _get_author,
            "title": _get_title,
            "journal": _get_journal,
            "year": _get_year,
            "volume": _get_volume,
            "number": _get_number,
            "pages": _get_pages,
            "month": _get_month,
            "booktitle": _get_booktitle,
            "note": None,
            "annote": None,
            "howpublished": None,
            "editor": _get_editor,
            "series": None,
            "address": _get_address,
            "organization": None,
            "publisher": _get_publisher,
            "key": _get_key,
            "edition": _get_edition,
            }

    form = {field: getter(record) for field, getter in getters.items() if getter}
    return create_citation_object(form)

def _get_entry_type(record):
    crossref_type = record.get("type")
    entry_type = CROSSREF_ENTRY_TYPES.get(crossref_type)
    if entry_type is None:
        raise ValueError(f"Unsupported Crossref work type: {crossref_type}")
    return entry_type

def _get_title(record):
    return (record.get("title") or [""])[0]

def _get_author(record):
    authors = _get_full_names_in_field(record, "author")
    return " and ".join(authors) or ""

def _get_full_names_in_field(record, field):
    return [" ".join(value for value in (person.get("given"), person.get("family")) if value)
    for person in record.get(field, [])]

def _get_journal(record):
    return (record.get("container-title") or [""])[0]

def _get_year(record):
    publication = _get_publication(record)
    date_parts = publication.get("date-parts", [[]])
    year = date_parts[0][0] if date_parts and date_parts[0] else ""
    return _validate_digit(year)

def _get_publication(record):
    return record.get("published-print") or \
    record.get("published-online") or \
    record.get("created", {})

def _get_volume(record):
    volume = record.get("volume") or ""
    return _validate_digit(volume)

def _get_number(record):
    number = record.get("issue") or ""
    return _validate_digit(number)

def _validate_digit(value):
    try:
        value = str(int(value))
    except (TypeError, ValueError):
        value = ""
    if not value.isdigit():
        value = ""
    return value

def _get_pages(record):
    pages = str(record.get("page") or record.get("article-number") or "")
    return re.sub(r"(?<=\d)-(?=\d)", "--", pages)

def _get_month(record):
    publication = _get_publication(record)
    date_parts = publication.get("date-parts", [[]])
    return date_parts[0][1] if date_parts and len(date_parts[0]) > 1 else ""

def _get_booktitle(record):
    return (record.get("container-title") or [""])[0]

def _get_editor(record):
    editors = _get_full_names_in_field(record, "editor")
    if len(editors) == 0:
        return _get_author(record)
    return " and ".join(editors)

def _get_address(record):
    return record.get("publisher-location") or ""

def _get_publisher(record):
    return record.get("publisher") or ""

def _get_key(record):
    return record.get("key") or ""

def _get_edition(record):
    return record.get("edition") or ""
