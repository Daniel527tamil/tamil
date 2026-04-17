from passlib.context import CryptContext
from jose import jwt
import datetime
import database

SECRET_KEY = "FARM_AI_SECRET_KEY"
ALGORITHM = "HS256"

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# ---------------- HASH PASSWORD ----------------

def hash_password(password):
    return pwd_context.hash(password)


def verify_password(plain, hashed):
    return pwd_context.verify(plain, hashed)


# ---------------- CREATE USER ----------------

def register_user(username, password, role):
    hashed = hash_password(password)
    database.create_user(username, hashed, role)

    return {"status": "user created"}


# ---------------- LOGIN USER ----------------

def login_user(username, password):
    user = database.get_user(username)

    if not user:
        return {"status": "error", "message": "User not found"}

    stored_password = user[2]

    if not verify_password(password, stored_password):
        return {"status": "error", "message": "Wrong password"}

    token = create_token({
        "username": username,
        "role": user[3]
    })

    return {
        "status": "success",
        "token": token,
        "role": user[3]
    }


# ---------------- JWT TOKEN ----------------

def create_token(data):
    payload = data.copy()
    payload["exp"] = datetime.datetime.utcnow() + datetime.timedelta(hours=6)

    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)