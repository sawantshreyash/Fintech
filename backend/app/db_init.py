from app.core.database import Base, engine
import app.models


def init_db():
    print("Registered tables:", list(Base.metadata.tables.keys()))

    if not Base.metadata.tables:
        raise RuntimeError("No SQLAlchemy models were registered.")

    Base.metadata.create_all(bind=engine)

    print("RecoverIQ database tables created successfully.")


if __name__ == "__main__":
    init_db()