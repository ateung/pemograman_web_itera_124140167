from sqlalchemy.orm import joinedload

from ..models import Category, Product
from .errors import DuplicateValueError


class ProductService:
    """Menangani operasi dan aturan bisnis produk."""

    @staticmethod
    def get_all_products(dbsession):
        """Mengambil produk aktif beserta kategori."""
        return (
            dbsession.query(Product)
            .options(joinedload(Product.category))
            .filter(Product.is_active.is_(True))
            .order_by(Product.id.asc())
            .all()
        )

    @staticmethod
    def get_product_by_id(dbsession, product_id):
        """Mengambil produk beserta kategori berdasarkan ID."""
        return (
            dbsession.query(Product)
            .options(joinedload(Product.category))
            .filter_by(id=product_id)
            .first()
        )

    @staticmethod
    def get_product_by_sku(dbsession, sku):
        """Mencari produk berdasarkan SKU unik."""
        return dbsession.query(Product).filter_by(sku=sku).first()

    @staticmethod
    def create_product(dbsession, product_data):
        """Membuat produk setelah memeriksa SKU dan kategori."""
        if ProductService.get_product_by_sku(dbsession, product_data["sku"]):
            raise DuplicateValueError("SKU produk sudah digunakan.")
        if dbsession.get(Category, product_data["category_id"]) is None:
            raise LookupError("Kategori tidak ditemukan.")

        product = Product(**product_data)
        dbsession.add(product)
        dbsession.flush()
        return product

    @staticmethod
    def update_product(dbsession, product, update_data):
        """Memperbarui produk dan memeriksa kategori tujuan."""
        category_id = update_data.get("category_id")
        if category_id is not None and dbsession.get(Category, category_id) is None:
            raise LookupError("Kategori tidak ditemukan.")

        for field, value in update_data.items():
            setattr(product, field, value)
        dbsession.flush()
        return product

    @staticmethod
    def delete_product(dbsession, product):
        """Menonaktifkan produk tanpa menghapus riwayatnya."""
        product.is_active = False
        dbsession.flush()
