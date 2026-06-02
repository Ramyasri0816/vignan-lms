from fastapi import FastAPI, Request
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

from database.connection import Base, engine
from routers import auth

# ======================================================
# FASTAPI APP
# ======================================================

app = FastAPI()

# ======================================================
# DATABASE
# ======================================================

Base.metadata.create_all(bind=engine)

# ======================================================
# STATIC FILES
# ======================================================

app.mount(
    "/static",
    StaticFiles(directory="static"),
    name="static"
)

# ======================================================
# TEMPLATES
# ======================================================

templates = Jinja2Templates(
    directory="templates"
)

# ======================================================
# AUTH ROUTER
# ======================================================

app.include_router(auth.router)

# ======================================================
# LANDING PAGE
# ======================================================

@app.get("/")
def landing_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )

# ======================================================
# AUTH PAGE
# ======================================================

@app.get("/auth")
def auth_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="auth.html"
    )

# ======================================================
# LOGIN PAGE
# ======================================================

@app.get("/login")
def login_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="login.html"
    )

# ======================================================
# SIGNUP PAGE
# ======================================================

@app.get("/signup")
def signup_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="signup.html"
    )

# ======================================================
# STUDENT DASHBOARD
# ======================================================

@app.get("/student-dashboard")
def student_dashboard(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="student_dashboard.html"
    )

@app.get("/courses")
def courses_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="courses.html"
    )

@app.get("/assignments")
def assignments_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="assignments.html"
    )

@app.get("/attendance")
def attendance_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="attendance.html"
    )

@app.get("/quizzes")
def quizzes_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="quizzes.html"
    )

@app.get("/compiler")
def compiler_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="compiler.html"
    )

@app.get("/profile")
def profile_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="profile.html"
    )

# ======================================================
# CODING PROBLEMS
# ======================================================

@app.get("/coding-problems")
def coding_problems(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="coding_problems.html"
    )

# ======================================================
# FACULTY DASHBOARD
# ======================================================

@app.get("/faculty-dashboard")
def faculty_dashboard(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="faculty_dashboard.html"
    )

@app.get("/faculty-courses")
def faculty_courses(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="faculty_courses.html"
    )

@app.get("/faculty-students")
def faculty_students(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="faculty_students.html"
    )

@app.get("/faculty-coding")
def faculty_coding(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="faculty_coding.html"
    )

@app.get("/faculty-profile")
def faculty_profile(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="faculty_profile.html"
    )

# ======================================================
# FACULTY ASSIGNMENTS
# ======================================================

@app.get("/faculty-assignments")
def faculty_assignments(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="faculty_assignments.html"
    )

# ======================================================
# FACULTY ATTENDANCE
# ======================================================

@app.get("/faculty-attendance")
def faculty_attendance(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="faculty_attendance.html"
    )

# ======================================================
# HOD DASHBOARD
# ======================================================

@app.get("/hod-dashboard")
def hod_dashboard(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="hod_dashboard.html"
    )

@app.get("/manage-faculty")
def manage_faculty(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="manage_faculty.html"
    )

@app.get("/manage-students")
def manage_students(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="manage_students.html"
    )

@app.get("/department")
def department_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="department.html"
    )

@app.get("/coding-reports")
def coding_reports(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="coding_reports.html"
    )

@app.get("/analytics")
def analytics_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="coding_reports.html"
    )

@app.get("/hod-profile")
def hod_profile(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="hod_profile.html"
    )

# ======================================================
# FORGOT PASSWORD PAGE
# ======================================================

@app.get("/forgot-password")
def forgot_password_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="forgot_password.html"
    )

# ======================================================
# VERIFY OTP PAGE
# ======================================================

@app.get("/verify-otp")
def verify_otp_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="verify_otp.html"
    )

# ======================================================
# RESET PASSWORD PAGE
# ======================================================

@app.get("/reset-password")
def reset_password_page(request: Request):

    return templates.TemplateResponse(
        request=request,
        name="reset_password.html"
    )