import pytest
from products_api import main
from products_api.models import Base
from sqlalchemy import create_engine
from webtest import TestApp


@pytest.fixture
def client(tmp_path):
    """Membuat Pyramid TestApp dengan database SQLite sementara."""
    database_path = tmp_path / "products-test.sqlite"
    database_url = f"sqlite:///{database_path.as_posix()}"
    engine = create_engine(database_url)
    Base.metadata.create_all(engine)
    app = TestApp(
        main({}, **{"sqlalchemy.url": database_url, "dbengine": engine})
    )
    yield app
    engine.dispose()


def test_category_crud(client):
    """Menguji endpoint kategori dan validasi nama yang unik."""
    assert client.get("/api/v1/categories").json == []

    created = client.post_json(
        "/api/v1/categories",
        {"name": "Elektronik", "description": "Perangkat elektronik."},
    )
    assert created.status_int == 201
    category_id = created.json["id"]
    assert client.get(f"/api/v1/categories/{category_id}").json["name"] == "Elektronik"

    client.post_json(
        "/api/v1/categories", {"name": "Elektronik"}, status=409
    )
    updated = client.put_json(
        f"/api/v1/categories/{category_id}", {"description": "Barang elektronik."}
    )
    assert updated.json["description"] == "Barang elektronik."

    client.delete(f"/api/v1/categories/{category_id}", status=204)
    client.get(f"/api/v1/categories/{category_id}", status=404)


def test_product_crud_and_category_relation(client):
    """Menguji CRUD produk, validasi harga/SKU, dan relasi kategori."""
    category = client.post_json(
        "/api/v1/categories", {"name": "Perlengkapan", "description": None}
    ).json
    category_id = category["id"]

    client.post_json(
        "/api/v1/products",
        {
            "name": "Mouse Kabel",
            "price": 0,
            "sku": "SKU-0001",
            "category_id": category_id,
        },
        status=400,
    )
    client.post_json(
        "/api/v1/products",
        {
            "name": "Mouse Kabel",
            "price": 100000,
            "sku": "SKU-0001",
            "category_id": 999,
        },
        status=400,
    )

    created = client.post_json(
        "/api/v1/products",
        {
            "name": "Mouse Kabel",
            "description": "Mouse USB sederhana.",
            "price": 85000,
            "sku": "SKU-0001",
            "category_id": category_id,
        },
    )
    assert created.status_int == 201
    product_id = created.json["id"]
    assert created.json["category"]["name"] == "Perlengkapan"

    client.post_json(
        "/api/v1/products",
        {
            "name": "Mouse Duplikat",
            "price": 90000,
            "sku": "SKU-0001",
            "category_id": category_id,
        },
        status=409,
    )

    assert len(client.get("/api/v1/products").json) == 1
    detail = client.get(f"/api/v1/products/{product_id}")
    assert detail.json["sku"] == "SKU-0001"

    updated = client.put_json(
        f"/api/v1/products/{product_id}", {"price": 95000}
    )
    assert updated.json["price"] == 95000

    client.delete(f"/api/v1/categories/{category_id}", status=409)
    client.delete(f"/api/v1/products/{product_id}", status=204)
    assert client.get("/api/v1/products").json == []
    client.get(f"/api/v1/products/{product_id}", status=404)
