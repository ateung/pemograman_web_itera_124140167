from marshmallow import ValidationError
from pyramid.httpexceptions import HTTPBadRequest


def load_request_data(request, schema):
    """Memvalidasi body JSON dan mengembalikan data atau respons 400."""
    try:
        payload = request.json_body
    except (ValueError, TypeError):
        return None, HTTPBadRequest(
            json_body={"errors": {"body": ["Payload JSON tidak valid."]}}
        )

    try:
        data = schema.load(payload)
    except ValidationError as error:
        return None, HTTPBadRequest(json_body={"errors": error.messages})

    return data, None
