from app.database.base import Base
from app.database.connection import engine
from app.models import Sign


def init_db():
    Base.metadata.create_all(bind=engine)
    print("Database tables created successfully.")


if __name__ == "__main__":
    init_db()