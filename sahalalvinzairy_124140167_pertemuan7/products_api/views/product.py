from pyramid.httpexceptions import (
    HTTPBadRequest,
    HTTPConflict,
    HTTPNoContent,
    HTTPNotFound,
)
from pyramid.view import view_config

from ..schemas.product import ProductSchema, ProductUpdateSchema
from ..services.errors import DuplicateValueError
from ..services.product import ProductService
from .helpers import load_request_data


@view_config(route_name="product_list", request_method="GET", renderer="json")
def get_products(request):
    """Menampilkan seluruh produk aktif."""
    products = ProductService.get_all_products(request.dbsession)
    return ProductSchema(many=True).dump(products)


@view_config(route_name="product_detail", request_method="GET", renderer="json")
def get_product(request):
    """Menampilkan produk aktif berdasarkan ID."""
    product = ProductService.get_product_by_id(
        request.dbsession, int(request.matchdict["id"])
    )
    if product is None or not product.is_active:
        return HTTPNotFound(json_body={"error": "Produk tidak ditemukan."})
    return ProductSchema().dump(product)


@view_config(route_name="product_create", request_method="POST", renderer="json")
def create_product(request):
    """Memvalidasi dan menambahkan produk baru."""
    data, error_response = load_request_data(request, ProductSchema())
    if error_response:
        return error_response

    try:
        product = ProductService.create_product(request.dbsession, data)
    except DuplicateValueError as error:
        return HTTPConflict(json_body={"error": str(error)})
    except LookupError as error:
        return HTTPBadRequest(json_body={"errors": {"category_id": [str(error)]}})

    request.response.status_code = 201
    return ProductSchema().dump(product)


@view_config(route_name="product_update", request_method="PUT", renderer="json")
def update_product(request):
    """Memperbarui produk aktif; SKU tidak dapat diubah."""
    product = ProductService.get_product_by_id(
        request.dbsession, int(request.matchdict["id"])
    )
    if product is None or not product.is_active:
        return HTTPNotFound(json_body={"error": "Produk tidak ditemukan."})

    data, error_response = load_request_data(request, ProductUpdateSchema())
    if error_response:
        return error_response
    if not data:
        return HTTPBadRequest(json_body={"errors": {"body": ["Tidak ada perubahan."]}})

    try:
        product = ProductService.update_product(request.dbsession, product, data)
    except LookupError as error:
        return HTTPBadRequest(json_body={"errors": {"category_id": [str(error)]}})
    return ProductSchema().dump(product)


@view_config(route_name="product_delete", request_method="DELETE")
def delete_product(request):
    """Menonaktifkan produk tanpa menghapus data riwayatnya."""
    product = ProductService.get_product_by_id(
        request.dbsession, int(request.matchdict["id"])
    )
    if product is None or not product.is_active:
        return HTTPNotFound(json_body={"error": "Produk tidak ditemukan."})

    ProductService.delete_product(request.dbsession, product)
    return HTTPNoContent()
