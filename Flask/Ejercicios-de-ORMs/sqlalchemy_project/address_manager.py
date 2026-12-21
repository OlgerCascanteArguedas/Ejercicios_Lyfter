
from models import Address, User


class AddressManager:

    def __init__(self, session):
        self.session = session

    def create_address(self, address, city, user_id):
        user = self.session.get(User, user_id)

        if user is None:
            print("Usuario no encontrado.")
            return

        new_address = Address(
            address=address,
            city=city,
            user_id=user_id
        )

        self.session.add(new_address)
        self.session.commit()

        print("Dirección creada correctamente.")
        return new_address

    def update_address(self, address_id, address, city):
        current_address = self.session.get(
            Address, address_id
        )

        if current_address is None:
            print("Dirección no encontrada.")
            return

        current_address.address = address
        current_address.city = city

        self.session.commit()
        print("Dirección actualizada correctamente.")

    def delete_address(self, address_id):
        address = self.session.get(Address, address_id)

        if address is None:
            print("Dirección no encontrada.")
            return

        self.session.delete(address)
        self.session.commit()

        print("Dirección eliminada correctamente.")

    def get_all_addresses(self):
        return self.session.query(Address).all()
