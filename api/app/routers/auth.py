from fastapi import APIRouter, Depends, HTTPException, Response, Request
from pydantic import BaseModel
from passlib.context import CryptContext
from itsdangerous import URLSafeTimedSerializer, BadSignature, SignatureExpired
import os, time

router = APIRouter(prefix="/api/auth", tags=["auth"])
pwd = CryptContext(schemes=["bcrypt"], deprecated="auto")
SECRET = os.getenv("SECRET_KEY", "dev-secret")
SER = URLSafeTimedSerializer(SECRET, salt="session")
COOKIE = "session"
MAX_AGE = 60*60*8  # 8h

# Demo store (E6 reemplaza con DB)
USERS = {
    "admin": {"username":"admin", "pass_hash": pwd.hash("admin123"), "name":"Admin"}
}

class LoginIn(BaseModel):
    username: str
    password: str

def set_session(res: Response, username: str):
    token = SER.dumps({"u": username, "t": int(time.time())})
    res.set_cookie(
        key=COOKIE, value=token, httponly=True, samesite="lax",
        secure=False, max_age=MAX_AGE, path="/"
    )

def get_user_from_cookie(req: Request):
    token = req.cookies.get(COOKIE)
    if not token:
        raise HTTPException(status_code=401, detail="not authenticated")
    try:
        data = SER.loads(token, max_age=MAX_AGE)
    except SignatureExpired:
        raise HTTPException(status_code=401, detail="session expired")
    except BadSignature:
        raise HTTPException(status_code=401, detail="invalid session")
    u = USERS.get(data["u"])
    if not u:
        raise HTTPException(status_code=401, detail="user not found")
    return {"username": u["username"], "name": u["name"]}

@router.post("/login")
def login(body: LoginIn, res: Response):
    user = USERS.get(body.username)
    if not user or not pwd.verify(body.password, user["pass_hash"]):
        raise HTTPException(status_code=401, detail="invalid credentials")
    set_session(res, user["username"])
    return {"ok": True}

@router.get("/me")
def me(user=Depends(get_user_from_cookie)):
    return user

@router.post("/logout")
def logout(res: Response):
    res.delete_cookie(COOKIE, path="/")
    return {"ok": True}
