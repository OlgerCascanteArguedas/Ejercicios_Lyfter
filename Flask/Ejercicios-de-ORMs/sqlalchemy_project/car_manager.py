
from models import Car, User


class CarManager:

    def __init__(self, session):
        self.session = session

    def create_car(self, brand, model, user_id=None):

        if user_id is not None:
            user = self.session.get(User, user_id)

            if user is None:
                print("Usuario no encontrado.")
                return

        car = Car(
            brand=brand,
            model=model,
            user_id=user_id
        )

        self.session.add(car)
        self.session.commit()

        print("Automóvil creado correctamente.")
        return car

    def update_car(self, car_id, brand, model):
        car = self.session.get(Car, car_id)

        if car is None:
            print("Automóvil no encontrado.")
            return

        car.brand = brand
        car.model = model

        self.session.commit()
        print("Automóvil actualizado correctamente.")

    def delete_car(self, car_id):
        car = self.session.get(Car, car_id)

        if car is None:
            print("Automóvil no encontrado.")
            return

        self.session.delete(car)
        self.session.commit()

        print("Automóvil eliminado correctamente.")

    def associate_car(self, car_id, user_id):
        car = self.session.get(Car, car_id)
        user = self.session.get(User, user_id)

        if car is None:
            print("Automóvil no encontrado.")
            return

        if user is None:
            print("Usuario no encontrado.")
            return

        car.user_id = user.id

        self.session.commit()
        print("Automóvil asociado correctamente.")

    def get_all_cars(self):
        return self.session.query(Car).all()
