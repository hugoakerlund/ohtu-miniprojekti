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
    return [dict(row) for row in result.mappings().all()]

def get_citation_by_id(citation_id):
    sql = f"""SELECT id, {ALL_FIELDS_STR} FROM citations WHERE id = :id"""
    result = db.session.execute(text(sql), {"id": citation_id})
    return result.mappings().all()[0]

def get_entry_types():
    sql = "SELECT name FROM entry_types"
    result = db.session.execute(text(sql))
    entry_types = result.fetchall()
    return [entry[0] for entry in entry_types]

def create_citation(form):
    sql = f"""INSERT INTO citations ({ALL_FIELDS_STR})
             VALUES ({ALL_VALUES_STR})"""
    db.session.execute(text(sql), form)
    db.session.commit()

def update_citation(form, citation_id):
    sql = f"""UPDATE citations
              SET {ALL_UPDATES_STR}
              WHERE id = :id"""

    params = dict(form)
    params["id"] = citation_id
    db.session.execute(text(sql), params)
    db.session.commit()

def delete_citation(citation_id):
    sql = """DELETE FROM citations WHERE id = :id"""
    db.session.execute(text(sql), {"id": citation_id})
    db.session.commit()


def find_citation(query):
    sql = f"""SELECT id, {ALL_FIELDS_STR}
              FROM citations
              WHERE title LIKE :query
                 OR author LIKE :query
                 OR journal LIKE :query
              ORDER BY id"""
    result = db.session.execute(text(sql), {"query": f"%{query}%"})
    return [dict(row) for row in result.mappings().all()]
