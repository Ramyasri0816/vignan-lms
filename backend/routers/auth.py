from fastapi import APIRouter, Depends, Form, HTTPException
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from database.connection import SessionLocal
from database.models import User

from passlib.context import CryptContext
from jose import jwt

router = APIRouter()

# ==========================================
# JWT CONFIG
# ==========================================

SECRET_KEY = "supersecretkey"

ALGORITHM = "HS256"

# ==========================================
# PASSWORD HASHING
# ==========================================

pwd_context = CryptContext(
    schemes=["bcrypt"],
    deprecated="auto"
)

# ==========================================
# DATABASE SESSION
# ==========================================

def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()

# ==========================================
# SIGNUP
# ==========================================

@router.post("/signup")
def signup(

    full_name: str = Form(...),

    email: str = Form(...),

    password: str = Form(...),

    role: str = Form(...),

    department: str = Form(...),

    db: Session = Depends(get_db)

):

    # CHECK EXISTING USER

    existing_user = db.query(User).filter(
        User.email == email
    ).first()

    if existing_user:

        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    # HASH PASSWORD

    hashed_password = pwd_context.hash(
        password[:72]
    )

    # CREATE USER

    new_user = User(

        full_name=full_name,

        email=email,

        password=hashed_password,

        role=role,

        department=department
    )

    db.add(new_user)

    db.commit()

    # ROLE BASED REDIRECT

    if role == "student":

        return RedirectResponse(
            url="/student-dashboard",
            status_code=303
        )

    elif role == "faculty":

        return RedirectResponse(
            url="/faculty-dashboard",
            status_code=303
        )

    elif role == "hod":

        return RedirectResponse(
            url="/hod-dashboard",
            status_code=303
        )

# ==========================================
# LOGIN
# ==========================================

@router.post("/login")
def login(

    email: str = Form(...),

    password: str = Form(...),

    db: Session = Depends(get_db)

):

    # FIND USER

    user = db.query(User).filter(
        User.email == email
    ).first()

    # USER NOT FOUND

    if not user:

        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    # PASSWORD CHECK

    if not pwd_context.verify(
        password[:72],
        user.password
    ):

        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )

    # CREATE JWT TOKEN

    token = jwt.encode(

        {
            "sub": user.email,
            "role": user.role
        },

        SECRET_KEY,

        algorithm=ALGORITHM
    )

    # ROLE BASED LOGIN

    if user.role == "student":

        response = RedirectResponse(
            url="/student-dashboard",
            status_code=303
        )

    elif user.role == "faculty":

        response = RedirectResponse(
            url="/faculty-dashboard",
            status_code=303
        )

    elif user.role == "hod":

        response = RedirectResponse(
            url="/hod-dashboard",
            status_code=303
        )

    # STORE TOKEN IN COOKIE

    response.set_cookie(
        key="access_token",
        value=token,
        httponly=True
    )

    return response

# ==========================================
# LOGOUT
# ==========================================

@router.get("/logout")
def logout():

    response = RedirectResponse(
        url="/",
        status_code=303
    )

    response.delete_cookie(
        key="access_token"
    )

    return response