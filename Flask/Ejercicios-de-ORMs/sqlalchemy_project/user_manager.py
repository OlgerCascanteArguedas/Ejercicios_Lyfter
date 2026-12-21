
from models import User


class UserManager:

    def __init__(self, session):
        self.session = session

    def create_user(self, name, email):
        user = User(name=name, email=email)

        self.session.add(user)
        self.session.commit()

        print("Usuario creado correctamente.")
        return user

    def update_user(self, user_id, name, email):
        user = self.session.get(User, user_id)

        if user is None:
            print("Usuario no encontrado.")
            return

        user.name = name
        user.email = email

        self.session.commit()
        print("Usuario actualizado correctamente.")

    def delete_user(self, user_id):
        user = self.session.get(User, user_id)

        if user is None:
            print("Usuario no encontrado.")
            return

        self.session.delete(user)
        self.session.commit()

        print("Usuario eliminado correctamente.")

    def get_all_users(self):
        return self.session.query(User).all()
