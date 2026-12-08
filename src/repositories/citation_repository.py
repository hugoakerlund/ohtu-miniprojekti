from sqlalchemy import text
from config import db

ALL_FIELDS = ["entry_type",
              "author",
              "title",
              "journal",
              "year",
              "volume",
              "number",
              "pages",
              "month",
              "booktitle",
              "note",
              "annote",
              "howpublished",
              "editor",
              "series",
              "address",
              "organization",
              "publisher",
              "key",
              "edition"]

ALL_VALUES = [":" + field for field in ALL_FIELDS]
ALL_FIELDS_STR = ",".join(ALL_FIELDS)
ALL_VALUES_STR = ",".join(ALL_VALUES)
ALL_UPDATES_STR = ", ".join(f"{field} = :{field}" for field in ALL_FIELDS)


def get_citations():
    sql = f"""SELECT id, {ALL_FIELDS_STR} FROM citations"""
    result = db.session.execute(text(sql))
    citations = [dict(row) for row in result.mappings().all()]

    for citation in citations:
        citation["tags"] = ", ".join(get_citation_tags(citation["id"]))

    return citations

def get_citation_by_id(citation_id):
    sql = f"""SELECT id, {ALL_FIELDS_STR} FROM citations WHERE id = :id"""
    result = db.session.execute(text(sql), {"id": citation_id})
    citation = dict(result.mappings().all()[0])

    citation["tags"] = ", ".join(get_citation_tags(citation_id))
    return citation

def get_entry_types():
    sql = "SELECT name FROM entry_types"
    result = db.session.execute(text(sql))
    entry_types = result.fetchall()
    return [entry[0] for entry in entry_types]

def create_citation(form, tags=""):
    sql = f"""INSERT INTO citations ({ALL_FIELDS_STR})
              VALUES ({ALL_VALUES_STR})"""
    result = db.session.execute(text(sql), form)
    citation_id = result.lastrowid
    update_tags(citation_id, tags)
    db.session.commit()

def update_citation(form, citation_id, tags=None):
    sql = f"""UPDATE citations
              SET {ALL_UPDATES_STR}
              WHERE id = :id"""

    params = dict(form)
    params["id"] = citation_id
    db.session.execute(text(sql), params)
    if tags is not None:
        update_tags(citation_id, tags)
    db.session.commit()

def delete_citation(citation_id):
    sql = """DELETE FROM citation_tags WHERE citation_id = :id"""
    db.session.execute(text(sql), {"id": citation_id})

    sql = """DELETE FROM citations WHERE id = :id"""
    db.session.execute(text(sql), {"id": citation_id})

    remove_unused_tags()
    db.session.commit()


def find_citation(query, tag=None):
    sql = f"""SELECT id, {ALL_FIELDS_STR}
              FROM citations
              WHERE (title LIKE :query
                 OR author LIKE :query
                 OR journal LIKE :query
                 OR id IN (SELECT citation_tags.citation_id
                             FROM citation_tags
                             JOIN tags ON tags.id = citation_tags.tag_id
                             WHERE tags.name LIKE :query))
              AND (:tag IS NULL OR id IN (SELECT citation_tags.citation_id
                                            FROM citation_tags
                                            JOIN tags ON tags.id = citation_tags.tag_id
                                            WHERE tags.name = :tag))
              ORDER BY id"""
    result = db.session.execute(text(sql), {"query": f"%{query}%", "tag": tag})
    citations = [dict(row) for row in result.mappings().all()]

    for citation in citations:
        citation["tags"] = ", ".join(get_citation_tags(citation["id"]))

    return citations

def get_tags():
    sql = """SELECT DISTINCT tags.name
             FROM tags
             JOIN citation_tags ON tags.id = citation_tags.tag_id
             ORDER BY tags.name"""
    result = db.session.execute(text(sql))
    return [row[0] for row in result.fetchall()]

def get_citation_tags(citation_id):
    sql = """SELECT tags.name
             FROM tags
             JOIN citation_tags ON tags.id = citation_tags.tag_id
             WHERE citation_tags.citation_id = :citation_id
             ORDER BY tags.name"""
    result = db.session.execute(text(sql), {"citation_id": citation_id})
    return [row[0] for row in result.fetchall()]

def add_tag(citation_id, name):
    sql = "INSERT OR IGNORE INTO tags (name) VALUES (:name)"
    db.session.execute(text(sql), {"name": name})

    sql = """INSERT OR IGNORE INTO citation_tags (citation_id, tag_id)
             SELECT :citation_id, id
             FROM tags
             WHERE name = :name"""
    db.session.execute(text(sql), {"citation_id": citation_id, "name": name})

def remove_unused_tags():
    sql = """DELETE FROM tags
             WHERE id NOT IN (
             SELECT tag_id FROM citation_tags)"""
    db.session.execute(text(sql))

def update_tags(citation_id, tags):
    sql = """DELETE FROM citation_tags
             WHERE citation_id = :citation_id"""
    db.session.execute(text(sql), {"citation_id": citation_id})

    for tag in tags.split(","):
        name = tag.strip().lower()
        if name:
            add_tag(citation_id, name)
    remove_unused_tags()
