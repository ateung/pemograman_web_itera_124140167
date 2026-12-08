from pyramid.httpexceptions import HTTPConflict, HTTPNotFound, HTTPNoContent
from pyramid.view import view_config

from ..schemas.category import CategorySchema, CategoryUpdateSchema
from ..services.category import CategoryService
from ..services.errors import DuplicateValueError, RelatedResourceError
from .helpers import load_request_data


@view_config(route_name="category_list", request_method="GET", renderer="json")
def get_categories(request):
    """Menampilkan seluruh kategori."""
    categories = CategoryService.get_all_categories(request.dbsession)
    return CategorySchema(many=True).dump(categories)


@view_config(route_name="category_detail", request_method="GET", renderer="json")
def get_category(request):
    """Menampilkan satu kategori berdasarkan ID."""
    category = CategoryService.get_category_by_id(
        request.dbsession, int(request.matchdict["id"])
    )
    if category is None:
        return HTTPNotFound(json_body={"error": "Kategori tidak ditemukan."})
    return CategorySchema().dump(category)


@view_config(route_name="category_create", request_method="POST", renderer="json")
def create_category(request):
    """Memvalidasi dan menambahkan kategori."""
    data, error_response = load_request_data(request, CategorySchema())
    if error_response:
        return error_response

    try:
        category = CategoryService.create_category(request.dbsession, data)
    except DuplicateValueError as error:
        return HTTPConflict(json_body={"error": str(error)})

    request.response.status_code = 201
    return CategorySchema().dump(category)


@view_config(route_name="category_update", request_method="PUT", renderer="json")
def update_category(request):
    """Memperbarui kategori yang sudah ada."""
    category = CategoryService.get_category_by_id(
        request.dbsession, int(request.matchdict["id"])
    )
    if category is None:
        return HTTPNotFound(json_body={"error": "Kategori tidak ditemukan."})

    data, error_response = load_request_data(request, CategoryUpdateSchema())
    if error_response:
        return error_response
    if not data:
        return HTTPConflict(json_body={"error": "Tidak ada data untuk diperbarui."})

    try:
        category = CategoryService.update_category(request.dbsession, category, data)
    except DuplicateValueError as error:
        return HTTPConflict(json_body={"error": str(error)})
    return CategorySchema().dump(category)


@view_config(route_name="category_delete", request_method="DELETE")
def delete_category(request):
    """Menghapus kategori yang belum mempunyai produk."""
    category = CategoryService.get_category_by_id(
        request.dbsession, int(request.matchdict["id"])
    )
    if category is None:
        return HTTPNotFound(json_body={"error": "Kategori tidak ditemukan."})

    try:
        CategoryService.delete_category(request.dbsession, category)
    except RelatedResourceError as error:
        return HTTPConflict(json_body={"error": str(error)})
    return HTTPNoContent()
