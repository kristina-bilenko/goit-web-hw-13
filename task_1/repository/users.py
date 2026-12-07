from sqlalchemy import select

from libgravatar import Gravatar
from sqlalchemy.orm import Session

from task_1.models import User
from task_1.schemas import UserModel


async def get_user_by_email(email: str, db: Session) -> User | None:
    return db.scalar(select(User).where(User.email == email))


async def create_user(body: UserModel, db: Session) -> User:
    avatar = None

    try:
        g = Gravatar(body.email)
        avatar = g.get_image()
    except Exception as e:
        print(e)

    new_user = User(
        username=body.username,
        email=body.email,
        password=body.password,
        avatar=avatar
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return new_user


async def update_token(user: User, token: str | None, db: Session) -> None:
    user.refresh_token = token
    db.commit()

async def confirmed_email(email: str, db: Session) -> None:
    user = await get_user_by_email(email, db)
    user.confirmed = True
    db.commit()

async def update_avatar(email, url: str, db: Session) -> User:
    user = await get_user_by_email(email, db)
    user.avatar = url
    db.commit()
    return user

