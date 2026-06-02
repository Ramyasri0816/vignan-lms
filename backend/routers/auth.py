from fastapi import APIRouter, Depends, Form, HTTPException
from fastapi.responses import RedirectResponse
from sqlalchemy.orm import Session

from database.connection import SessionLocal
from database.models import User

from passlib.context import CryptContext
from jose import jwt

import random
import smtplib

from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart

router = APIRouter()

# ==========================================
# OTP STORAGE
# ==========================================

otp_storage = {}

# ==========================================
# EMAIL CONFIG
# ==========================================

EMAIL_ADDRESS = "ramyasriinagalla60@gmail.com"
EMAIL_PASSWORD = "zldsgqmqjxtrdtkv"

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

    existing_user = db.query(User).filter(
        User.email == email
    ).first()

    if existing_user:

        raise HTTPException(
            status_code=400,
            detail="Email already registered"
        )

    hashed_password = pwd_context.hash(
        password[:72]
    )

    new_user = User(

        full_name=full_name,
        email=email,
        password=hashed_password,
        role=role,
        department=department

    )

    db.add(new_user)
    db.commit()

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

    user = db.query(User).filter(
        User.email == email
    ).first()

    if not user:

        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    if not pwd_context.verify(
        password[:72],
        user.password
    ):

        raise HTTPException(
            status_code=401,
            detail="Invalid password"
        )

    token = jwt.encode(

        {
            "sub": user.email,
            "role": user.role
        },

        SECRET_KEY,
        algorithm=ALGORITHM

    )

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

# ==========================================
# SEND OTP
# ==========================================

@router.post("/send-otp")
def send_otp(

    email: str = Form(...),
    db: Session = Depends(get_db)

):

    user = db.query(User).filter(
        User.email == email
    ).first()

    if not user:

        raise HTTPException(
            status_code=404,
            detail="Email not registered"
        )

    otp = str(random.randint(100000, 999999))

    otp_storage[email] = otp

    message = MIMEMultipart()

    message["From"] = EMAIL_ADDRESS
    message["To"] = email
    message["Subject"] = "Vignan LMS Password Reset OTP"

    body = f"""
Hello {user.full_name},

Your OTP is:

{otp}

Regards,
Vignan LMS ERP
"""

    message.attach(
        MIMEText(body, "plain")
    )

    try:

        server = smtplib.SMTP(
            "smtp.gmail.com",
            587
        )

        server.starttls()

        server.login(
            EMAIL_ADDRESS,
            EMAIL_PASSWORD
        )

        server.send_message(message)

        server.quit()

    except Exception as e:

        raise HTTPException(
            status_code=500,
            detail=str(e)
        )

    return RedirectResponse(
        url="/verify-otp",
        status_code=303
    )

# ==========================================
# VERIFY OTP
# ==========================================

@router.post("/verify-otp")
def verify_otp(

    email: str = Form(...),
    otp: str = Form(...)

):

    stored_otp = otp_storage.get(email)

    if not stored_otp:

        raise HTTPException(
            status_code=404,
            detail="OTP not found"
        )

    if stored_otp != otp:

        raise HTTPException(
            status_code=401,
            detail="Invalid OTP"
        )

    return RedirectResponse(
        url="/reset-password",
        status_code=303
    )

# ==========================================
# RESET PASSWORD
# ==========================================

@router.post("/reset-password")
def reset_password(

    email: str = Form(...),
    new_password: str = Form(...),
    db: Session = Depends(get_db)

):

    user = db.query(User).filter(
        User.email == email
    ).first()

    if not user:

        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    hashed_password = pwd_context.hash(
        new_password[:72]
    )

    user.password = hashed_password

    db.commit()

    if email in otp_storage:

        del otp_storage[email]

    return RedirectResponse(
        url="/login",
        status_code=303
    )