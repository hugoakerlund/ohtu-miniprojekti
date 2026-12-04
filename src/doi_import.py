# Import doi data over net from Crossref and convert it to a Citation. Doesn not support classes not supported by Citation class.

import json
import re

from typing import Any
from urllib.error import HTTPError, URLError
from urllib.parse import quote
from urllib.request import Request, urlopen

from entities.citation import Citation, create_citation_object

# What crossref spits out =/= our internals
# NOTE: These need to be updated if more citation type support is wanted
CROSSREF_ENTRY_TYPES = {
    "journal-article": "article",
    "book": "book",
    "proceedings-article": "inproceedings",
}

# This looks needlessly complex but it simply validates the DOI format and removes the URL part.
def _normalize_doi(doi: str) -> str:
    normalized_doi = re.sub(
        r"^https?://(?:dx\.)?doi\.org/", "", doi.strip(), flags=re.IGNORECASE
    )
    if not normalized_doi or not re.match(r"^10\.\d{4,9}/\S+$", normalized_doi):
        raise ValueError("Please provide a valid DOI")
    return normalized_doi

# Error handling
def _raise_crossref_error(exc: Exception, doi: str):
    if isinstance(exc, HTTPError):
        if exc.code == 404:
            raise ValueError(f"DOI not found: {doi}") from exc
        raise RuntimeError(f"Crossref request failed (HTTP {exc.code})") from exc
    if isinstance(exc, (URLError, TimeoutError)):
        raise RuntimeError("Could not retrieve DOI metadata from Crossref") from exc
    raise RuntimeError("Crossref returned invalid DOI metadata") from exc

# Takes care of fetching over network and parsing.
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

# Creates the citation object from a Crossref record.
# TODO: Separate into smaller methods
def _citation_from_record(record: dict[str, Any]) -> Citation:
    crossref_type = record.get("type")
    entry_type = CROSSREF_ENTRY_TYPES.get(crossref_type)
    if entry_type is None:
        raise ValueError(f"Unsupported Crossref work type: {crossref_type}")


    publication = (
        record.get("published-print")
        or record.get("published-online")
        or record.get("created", {})
    )
    date_parts = publication.get("date-parts", [[]])
    year = date_parts[0][0] if date_parts and date_parts[0] else None
    
    authors = [
        " ".join(value for value in (person.get("given"), person.get("family")) if value)
        for person in record.get("author", [])
    ]
    # Potential string/numeric conflict here
    pages = str(record.get("page") or record.get("article-number") or "")
    pages = re.sub(r"(?<=\d)-(?=\d)", "--", pages)
    
    editor = " and ".join(
        " ".join(
            value for value in (person.get("given"), person.get("family")) if value
        )
        for person in record.get("editor", [])
    )
    if not editor:
        editor = " and ".join(authors) if authors else ""

    form = {
        "entry_type": entry_type,
        "author": " and ".join(authors),
        "editor": editor,
        "title": (record.get("title") or [""])[0],
        "journal": (record.get("container-title") or [""])[0],
        "booktitle": (record.get("container-title") or [""])[0],
        "year": year or "",
        "volume": record.get("volume") or "",
        "number": record.get("issue") or "",
        "pages": pages,
        "month": "",
        "note": "",
        "annote": "",
        "series": "",
        "address": record.get("publisher-location") or "",
        "organization": "",
        "publisher": record.get("publisher") or "",
        "howpublished": "",
    }

    # Karsii numero fucgg...tionaalisuutta
    for field in ("volume", "number", "year"):
        try:
            form[field] = str(int(form[field]))
        except (TypeError, ValueError):
            form[field] = ""
        if not form[field].isdigit():
            form[field] = ""

    # Karsii pois turhat kentät
    form = {
        key: value
        for key, value in form.items()
        if value is not None and value != ""
    }
    return create_citation_object(form)

# Main function to be called from other modules
def import_doi_reference(doi: str) -> Citation:
    # Record is a dict with metadata
    normalized_doi = _normalize_doi(doi)
    record = _fetch_crossref_record(normalized_doi)
    return _citation_from_record(record)


if __name__ == "__main__":

    citation = import_doi_reference("10.1038/s41586-020-2649-2")
    fields = citation.get_fields()
    for key, value in fields.items():
        print(f"{key}: {value}")

    citation = import_doi_reference(
        "https://doi.org/10.4324/9781003021339"
    )
    fields = citation.get_fields()
    for key, value in fields.items():
        print(f"{key}: {value}")
        

