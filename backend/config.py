import os

from dotenv import load_dotenv

# Load settings from backend/.env (see .env.example)
load_dotenv(os.path.join(os.path.dirname(os.path.abspath(__file__)), '.env'))


def _require(name):
    value = os.environ.get(name)
    if not value:
        raise RuntimeError(
            f"Missing environment variable {name}. "
            "Copy backend/.env.example to backend/.env and fill it in."
        )
    return value


class Config:
    # Secret key used by Flask for signing sessions and cookies
    SECRET_KEY = _require('SECRET_KEY')

    # Local directory where uploaded PDFs are saved
    UPLOAD_FOLDER = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'local_pdf_store')

    # 16 MB upload limit
    MAX_CONTENT_LENGTH = 16 * 1024 * 1024

    # PostgreSQL connection string
    # Format: postgresql://<user>:<password>@<host>:<port>/<database>
    # SQLAlchemy 2.1+ maps plain "postgresql://" to the psycopg3 driver, but we
    # install psycopg2, so name the driver explicitly.
    SQLALCHEMY_DATABASE_URI = _require('DATABASE_URL').replace(
        'postgresql://', 'postgresql+psycopg2://', 1
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False
