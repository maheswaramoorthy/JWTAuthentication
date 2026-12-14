from fastapi import FastAPI, Request, Response, HTTPException
from datetime import datetime, timedelta
from jose import jwt, JWTError

app = FastAPI()

ALGORITHM = "HS256"
SECRET_KEY = "MY#SECRET#KEY"
TOKEN_EXPIRATION_MINUTES = 60

def create_session_token(username: str):
    print(f"Creating session token for user: {username}")
    payload = {"username": username}
    expiration = datetime.now() + timedelta(minutes=TOKEN_EXPIRATION_MINUTES)
    payload["exp"] = expiration.timestamp()
    token = jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)
    return token

def verify_session_token(token: str):
    print(f"Verifying session token: {token}")

    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
        print(f"Token payload: {payload}")

        return payload["username"]
    except JWTError as e:
        raise HTTPException(status_code=401, detail="Invalid or expired token") from e
    
@app.get("/")
async def read_root():
    return {"message": "Hello, World!"}


@app.post("/login")
async def login(username: str, password: str):
    if username == "admin" and password == "password":
        token = create_session_token(username)
        return {"message": "Login successful", "token": token}
    else:
        raise HTTPException(status_code=401, detail="Invalid credentials")


@app.get("/get_user")
def get_user(token: str):
    username = verify_session_token(token)
    if not username:
        raise HTTPException(status_code=401, detail="Invalid or expired token")

    return {"message": f"Hello, {username}!"}