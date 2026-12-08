def includeme(config):
    """Mendaftarkan rute API kategori dan produk."""
    config.add_route("home", "/")

    config.add_route("category_list", "/api/v1/categories", request_method="GET")
    config.add_route("category_create", "/api/v1/categories", request_method="POST")
    config.add_route(
        "category_detail", "/api/v1/categories/{id:\\d+}", request_method="GET"
    )
    config.add_route(
        "category_update", "/api/v1/categories/{id:\\d+}", request_method="PUT"
    )
    config.add_route(
        "category_delete", "/api/v1/categories/{id:\\d+}", request_method="DELETE"
    )

    config.add_route("product_list", "/api/v1/products", request_method="GET")
    config.add_route("product_create", "/api/v1/products", request_method="POST")
    config.add_route(
        "product_detail", "/api/v1/products/{id:\\d+}", request_method="GET"
    )
    config.add_route(
        "product_update", "/api/v1/products/{id:\\d+}", request_method="PUT"
    )
    config.add_route(
        "product_delete", "/api/v1/products/{id:\\d+}", request_method="DELETE"
    )
