from fastapi import FastAPI, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm
from datetime import datetime, timedelta, timezone
from jose import jwt, JWTError
from pwdlib import PasswordHash


app = FastAPI()

ALGORITHM = "HS256"
SECRET_KEY = "MY#SECRET#KEY"
TOKEN_EXPIRATION_MINUTES = 60

# Password hashing
password_hash = PasswordHash.recommended()

# OAuth2 configuration
oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

# Demo user database
fake_users_db = {
    "mahesh": {
        "username": "mahesh",
        "hashed_password": password_hash.hash("password123"),
        "role": "admin"
    }
}

# 1. Verify username and password
def authenticate_user(username: str, password: str):

    user = fake_users_db.get(username)

    if not user:
        return None

    if not password_hash.verify(
        password, user["hashed_password"]
    ):
        return None

    return user


# 2. Generate JWT token
def create_access_token(data: dict):

    to_encode = data.copy()

    expire = datetime.now(timezone.utc) + timedelta(
        minutes=TOKEN_EXPIRATION_MINUTES
    )

    to_encode.update({"exp": expire})

    token = jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token


# 3. Login API
@app.post("/login")
def login(form_data: OAuth2PasswordRequestForm = Depends()):

    user = authenticate_user(
        form_data.username,
        form_data.password
    )

    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid username or password"
        )

    access_token = create_access_token(
        data={"sub": user["username"], "role": user["role"]}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer"
    }


# 4. Verify JWT token
def get_current_user(token: str = Depends(oauth2_scheme)):

    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        username = payload.get("sub")

        if username is None:
            raise HTTPException(
                status_code=401,
                detail="Invalid token"
            )

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Token is invalid or expired"
        )

    user = fake_users_db.get(username)

    if user is None:
        raise HTTPException(
            status_code=401,
            detail="User not found"
        )

    return user


# 5. Protected API
@app.get("/profile")
def get_profile(current_user: dict = Depends(get_current_user)):

    return {
        "message": "Authentication successful",
        "username": current_user["username"],
        "role": current_user["role"]
    }
    
@app.get("/")
async def read_root():
    return {"message": "Hello, World!"}
