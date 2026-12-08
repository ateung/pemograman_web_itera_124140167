"""Mengisi kategori dan produk contoh ke database."""

import argparse

from pyramid.paster import get_appsettings, setup_logging
from sqlalchemy import engine_from_config
from sqlalchemy.orm import sessionmaker

from ..models import Category, Product, get_database_url


SEED_DATA = [
    {
        "name": "Elektronik",
        "description": "Perangkat elektronik dan aksesorinya.",
        "products": [
            {
                "name": "Keyboard Sederhana",
                "description": "Keyboard untuk penggunaan sehari-hari.",
                "price": 175000,
                "sku": "ELK-1001",
            },
            {
                "name": "Mouse Kabel",
                "description": "Mouse USB dengan desain sederhana.",
                "price": 85000,
                "sku": "ELK-1002",
            },
        ],
    },
    {
        "name": "Perlengkapan Kuliah",
        "description": "Barang untuk kegiatan belajar di kampus.",
        "products": [
            {
                "name": "Buku Catatan",
                "description": "Buku catatan bergaris 100 halaman.",
                "price": 22000,
                "sku": "KUL-2001",
            }
        ],
    },
]


def setup_models(dbsession):
    """Menambahkan data contoh tanpa membuat duplikat."""
    for category_data in SEED_DATA:
        category = (
            dbsession.query(Category)
            .filter_by(name=category_data["name"])
            .first()
        )
        if category is None:
            category = Category(
                name=category_data["name"],
                description=category_data["description"],
            )
            dbsession.add(category)
            dbsession.flush()

        for product_data in category_data["products"]:
            product = (
                dbsession.query(Product)
                .filter_by(sku=product_data["sku"])
                .first()
            )
            if product is None:
                dbsession.add(Product(category_id=category.id, **product_data))
    dbsession.commit()


def main(argv=None):
    """Membaca konfigurasi dan menjalankan seeding."""
    parser = argparse.ArgumentParser()
    parser.add_argument("config_uri", help="File INI, misalnya development.ini")
    args = parser.parse_args(argv)

    setup_logging(args.config_uri)
    settings = get_appsettings(args.config_uri)
    if not settings["sqlalchemy.url"].startswith("sqlite:"):
        settings["sqlalchemy.url"] = get_database_url()
    engine = engine_from_config(settings, prefix="sqlalchemy.")
    session = sessionmaker(bind=engine)()
    try:
        setup_models(session)
        print("Data kategori dan produk awal berhasil diperiksa.")
    finally:
        session.close()
        engine.dispose()


if __name__ == "__main__":
    main()
