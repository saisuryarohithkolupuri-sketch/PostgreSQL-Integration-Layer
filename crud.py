# crud.py

from models import User


def create_user(db, name, email):

    user = User(name=name, email=email)

    db.add(user)

    db.commit()

    db.refresh(user)

    return user


def get_users(db):

    return db.query(User).all()