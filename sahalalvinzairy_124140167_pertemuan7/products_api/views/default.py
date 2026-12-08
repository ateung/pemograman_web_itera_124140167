from pyramid.view import view_config


@view_config(route_name="home", renderer="json")
def home(request):
    """Menampilkan informasi singkat API."""
    return {"status": "ok", "service": "ProductsAPI"}
