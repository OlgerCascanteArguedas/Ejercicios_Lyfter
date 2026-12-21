
from database import Session
from create_tables import create_tables
from user_manager import UserManager
from car_manager import CarManager
from address_manager import AddressManager
from uuid import uuid4


def main():

    create_tables()

    session = Session()

    user_manager = UserManager(session)
    car_manager = CarManager(session)
    address_manager = AddressManager(session)

    try:

        # 1. Crear usuarios
        user = user_manager.create_user(
            "Olger",
            f"olger_{uuid4().hex[:8]}@gmail.com"
        )

        # 2. Crear automóvil sin usuario
        car = car_manager.create_car(
            "Mitsubishi",
            "Outlander"
        )

        # 3. Crear dirección
        address = address_manager.create_address(
            "Heredia Centro",
            "Heredia",
            user.id
        )

        # 4. Asociar automóvil al usuario
        car_manager.associate_car(
            car.id,
            user.id
        )

        # 5. Modificar usuario
        user_manager.update_user(
            user.id,
            "Olger Cascante",
            user.email
        )

        # 6. Modificar automóvil
        car_manager.update_car(
            car.id,
            "Mitsubishi",
            "Outlander 2025"
        )

        # 7. Modificar dirección
        address_manager.update_address(
            address.id,
            "San Francisco",
            "Heredia"
        )

        # 8. Consultar usuarios
        print("\n--- USUARIOS ---")

        for item in user_manager.get_all_users():
            print(item.id, item.name, item.email)

        # 9. Consultar automóviles
        print("\n--- AUTOMÓVILES ---")

        for item in car_manager.get_all_cars():
            print(
                item.id,
                item.brand,
                item.model,
                item.user_id
            )

        # 10. Consultar direcciones
        print("\n--- DIRECCIONES ---")

        for item in address_manager.get_all_addresses():
            print(
                item.id,
                item.address,
                item.city,
                item.user_id
            )

        # 11. Eliminar registros
        address_manager.delete_address(address.id)
        car_manager.delete_car(car.id)
        user_manager.delete_user(user.id)

    except Exception as error:
        session.rollback()
        print(f"Error: {error}")

    finally:
        session.close()


if __name__ == "__main__":
    main()
