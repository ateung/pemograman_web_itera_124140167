from marshmallow import Schema, fields, validate


class CategoryBriefSchema(Schema):
    """Informasi singkat kategori yang disertakan pada produk."""

    id = fields.Integer()
    name = fields.String()


class ProductSchema(Schema):
    """Bentuk data produk yang dikirim sebagai JSON."""

    id = fields.Integer(dump_only=True)
    name = fields.String(required=True, validate=validate.Length(min=2, max=100))
    description = fields.String(
        allow_none=True, validate=validate.Length(max=500), load_default=None
    )
    price = fields.Float(required=True, validate=validate.Range(min=0.01))
    sku = fields.String(required=True, validate=validate.Length(min=5, max=50))
    is_active = fields.Boolean(dump_only=True)
    category_id = fields.Integer(required=True, strict=True)
    category = fields.Nested(CategoryBriefSchema, dump_only=True)
    created_at = fields.DateTime(dump_only=True)
    updated_at = fields.DateTime(dump_only=True)


class ProductUpdateSchema(Schema):
    """Field produk yang dapat diubah tanpa mengganti SKU."""

    name = fields.String(validate=validate.Length(min=2, max=100))
    description = fields.String(
        allow_none=True, validate=validate.Length(max=500)
    )
    price = fields.Float(validate=validate.Range(min=0.01))
    category_id = fields.Integer(strict=True)
