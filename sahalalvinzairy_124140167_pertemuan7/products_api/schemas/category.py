from marshmallow import Schema, fields, validate


class CategorySchema(Schema):
    """Bentuk data kategori yang dikirim sebagai JSON."""

    id = fields.Integer(dump_only=True)
    name = fields.String(required=True, validate=validate.Length(min=2, max=80))
    description = fields.String(
        allow_none=True, validate=validate.Length(max=500), load_default=None
    )
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)


class CategoryUpdateSchema(Schema):
    """Field kategori yang boleh diperbarui."""

    name = fields.String(validate=validate.Length(min=2, max=80))
    description = fields.String(
        allow_none=True, validate=validate.Length(max=500)
    )
