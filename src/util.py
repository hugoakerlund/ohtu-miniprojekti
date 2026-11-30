from repositories.citation_repository import ALL_FIELDS

class UserInputError(Exception):
    pass

def get_citation_form(request):
    form = {}
    for field in ALL_FIELDS:
        value = request.form.get(field, None)
        if value:
            value = value.strip()
        form[field] = value
    return form
