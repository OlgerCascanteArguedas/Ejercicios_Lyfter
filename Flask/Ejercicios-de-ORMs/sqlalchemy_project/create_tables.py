from sqlalchemy import inspect
from database import engine, Base
from models import User, Car, Address


def create_tables():
    inspector = inspect(engine)

    for table in Base.metadata.sorted_tables:

        if inspector.has_table(table.name):
            print(f"La tabla {table.name} ya existe.")

        else:
            table.create(bind=engine, checkfirst=True)
            print(f"Tabla {table.name} creada correctamente.")


if __name__ == "__main__":
    create_tables()
