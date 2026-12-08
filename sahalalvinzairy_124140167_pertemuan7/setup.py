from setuptools import find_packages, setup


setup(
    name="products-api",
    version="0.1.0",
    description="REST API latihan untuk kategori dan produk",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "alembic>=1.13",
        "marshmallow>=3.19,<4.0",
        "psycopg2-binary>=2.9",
        "pyramid>=2.0",
        "pyramid-debugtoolbar>=4.12",
        "pyramid-tm>=2.5",
        "python-dotenv>=1.0",
        "sqlalchemy>=2.0",
        "transaction>=4.0",
        "waitress>=3.0",
        "zope.sqlalchemy>=3.1",
    ],
    extras_require={"testing": ["pytest>=8.0", "WebTest>=3.0"]},
    entry_points={"paste.app_factory": ["main = products_api:main"]},
)
