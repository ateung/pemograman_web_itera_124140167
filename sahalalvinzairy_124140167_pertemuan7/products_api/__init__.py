"""Aplikasi Pyramid untuk mengelola kategori dan produk."""

from pyramid.config import Configurator

from .models import get_database_url


def main(global_config, **settings):
    """Membuat aplikasi WSGI Pyramid dan menambahkan routes serta views."""
    database_url = str(settings.get("sqlalchemy.url", ""))
    if "dbengine" not in settings and not database_url.startswith("sqlite:"):
        settings["sqlalchemy.url"] = get_database_url()

    with Configurator(settings=settings) as config:
        config.include("pyramid_tm")
        config.include("products_api.models")
        config.include("products_api.routes")
        config.scan("products_api.views")
        return config.make_wsgi_app()
