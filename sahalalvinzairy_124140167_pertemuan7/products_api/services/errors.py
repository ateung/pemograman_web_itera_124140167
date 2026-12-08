class DuplicateValueError(Exception):
    """Dilempar saat nilai yang seharusnya unik sudah digunakan."""


class RelatedResourceError(Exception):
    """Dilempar saat data masih memiliki relasi yang mencegah penghapusan."""
