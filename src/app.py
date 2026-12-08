from flask import redirect, render_template, request, jsonify, flash, send_file
from db_helper import reset_db
from repositories.citation_repository import get_citations, get_entry_types, \
     create_citation, update_citation, delete_citation, find_citation, get_citation_by_id, get_tags
from config import app, test_env, export_dir
from util import UserInputError, get_citation_form
from export import export_citations
from entities.citation import create_citation_object
from doi_import import import_doi_citation

@app.route("/")
def index():
    citations = get_citations()
    return render_template("index.html", citations=citations)

@app.route("/new_citation")
def new_citation(filled=None):
    entry_types = get_entry_types()
    return render_template("new_citation.html", entry_types=entry_types, filled=filled)

@app.route("/doi_import", methods=["POST"])
def doi_import(filled=None):
    entry_types = get_entry_types()
    doi = request.form.get("doi", "").strip()
    if request.method == "POST":
        try:
            filled = import_doi_citation(doi).get_fields()
        except (ValueError, RuntimeError, UserInputError) as error:
            flash(str(error), "error")
    return render_template("new_citation.html", entry_types=entry_types, filled=filled, doi=doi)

@app.route("/create_citation", methods=["POST"])
def citation_creation():
    form = get_citation_form(request)
    tags = request.form.get("tags", "")
    try:
        citation = create_citation_object(form)
        create_citation(citation.get_fields(), tags)
        flash("Viite luotu.", "success")
        return redirect("/")

    except UserInputError as error:
        flash(str(error), "error")
        entry_types = get_entry_types()
        form["tags"] = tags

        return render_template("new_citation.html", entry_types=entry_types, filled=form)

# To use this route you have to know and use the citation's database id after citation/
@app.route("/citation/<int:citation_id>")
def show_citation(citation_id):
    # get all citations from the database, in a form of a list of dictionaries
    all_citations = get_citations()
    # pick the single dictionary where the id matches the citation_id
    citation = next((c for c in all_citations if c["id"] == citation_id), None)
    if not citation:
        return "Citation not found", 404
    # the whole dictionary is passed to the template.
    return render_template("citation.html", citation=citation)

@app.route("/delete_citations", methods=["POST"])
def citation_deletion():
    citation_ids = list(request.form)
    if len(citation_ids) > 0:
        for citation_id in citation_ids:
            delete_citation(citation_id)
        flash(f"Poistettu onnistuneesti {len(citation_ids)} viitettä.", "success")
    return redirect("/")

@app.route("/edit_citations", methods=["POST"])
def edit_deletion():
    citation_ids = list(request.form)
    if len(citation_ids) != 1:
        flash("Valitse yksi viite muokattavaksi.", "error")
        return redirect("/")

    citation = get_citation_by_id(citation_ids[0])
    entry_types = get_entry_types()
    citation_id = citation_ids[0]
    return render_template("edit_citation.html", entry_types=entry_types,
                           filled=citation, citation_id=citation_id)

@app.route("/update_citation", methods=["POST"])
def update_creation():
    form = get_citation_form(request)
    citation_id = request.form["citation_id"]
    tags = request.form.get("tags", "")

    try:
        citation = create_citation_object(form)
        update_citation(citation.get_fields(), citation_id, tags)
        flash("Viite muokattu.", "success")
        return redirect("/")

    except UserInputError as error:
        flash(str(error), "error")
        entry_types = get_entry_types()
        form["tags"] = tags

        return render_template("edit_citation.html", entry_types=entry_types, \
                               filled=form, citation_id=citation_id)

@app.route("/export_citations", methods=["POST"])
def citation_export():
    citation_ids = list(request.form)
    file_name = "uloste.bib"
    path = export_dir + "/" + file_name
    try:
        citations = []
        for citation in citation_ids:
            form = get_citation_by_id(citation)
            citation = create_citation_object(form)
            citations.append(citation)
        export_citations(citations, path)
        return send_file(path, as_attachment=True)
    except UserInputError as error:
        flash(str(error), "error")
    return redirect("/")

@app.route("/search")
def search():
    query = request.args.get("query", "")
    tag = request.args.get("tag")
    citations = []

    if query or tag:
        citations = find_citation(query, tag)

    return render_template("search.html", query=query, citations=citations, \
                           tags=get_tags(), selected_tag=tag)

# testausta varten oleva reitti
if test_env:
    @app.route("/reset_db")
    def reset_database():
        reset_db()
        return jsonify({ 'message': "db reset" })
