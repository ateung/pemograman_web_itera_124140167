from ..models import Category, Product
from .errors import DuplicateValueError, RelatedResourceError


class CategoryService:
    """Menangani operasi dan aturan bisnis kategori."""

    @staticmethod
    def get_all_categories(dbsession):
        """Mengambil semua kategori berdasarkan ID."""
        return dbsession.query(Category).order_by(Category.id.asc()).all()

    @staticmethod
    def get_category_by_id(dbsession, category_id):
        """Mengambil kategori berdasarkan ID."""
        return dbsession.get(Category, category_id)

    @staticmethod
    def get_category_by_name(dbsession, name):
        """Mencari kategori berdasarkan nama unik."""
        return dbsession.query(Category).filter_by(name=name).first()

    @staticmethod
    def create_category(dbsession, category_data):
        """Membuat kategori baru setelah memeriksa nama duplikat."""
        if CategoryService.get_category_by_name(dbsession, category_data["name"]):
            raise DuplicateValueError("Nama kategori sudah digunakan.")
        category = Category(**category_data)
        dbsession.add(category)
        dbsession.flush()
        return category

    @staticmethod
    def update_category(dbsession, category, update_data):
        """Memperbarui kategori dan menjaga nama tetap unik."""
        name = update_data.get("name")
        if name and name != category.name:
            duplicate = CategoryService.get_category_by_name(dbsession, name)
            if duplicate:
                raise DuplicateValueError("Nama kategori sudah digunakan.")

        for field, value in update_data.items():
            setattr(category, field, value)
        dbsession.flush()
        return category

    @staticmethod
    def delete_category(dbsession, category):
        """Menghapus kategori yang belum dipakai produk."""
        has_products = (
            dbsession.query(Product).filter_by(category_id=category.id).first()
        )
        if has_products:
            raise RelatedResourceError(
                "Kategori belum bisa dihapus karena masih memiliki produk."
            )
        dbsession.delete(category)
        dbsession.flush()
