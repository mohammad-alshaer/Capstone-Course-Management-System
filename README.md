# 🎓 Course Management System

![Homepage Screenshot](assets/course-management-system-homepage.png)

---

## 📝 Overview

The **Course Management System** is a web-based platform that enables instructors to create and manage courses, while allowing students to enroll, view lessons, and track their progress — all in one place.  

This project was built as part of the **General Assembly Software Engineering Career Bridging Program** to demonstrate full-stack development skills using Django, PostgreSQL, and clean front-end design.

The main goal of the project was to create an idea that encapsulates everything learned during the program which includes supporting multiple user roles (Instructor and Student), with secure authentication, clear data relationships, and CRUD functionality for all key models.

---

## ⚙️ Tech Stack

**Backend:** Django Framework  
**Database:** PostgreSQL  
**Frontend:** HTML, CSS  
**Deployment:** Render / Gunicorn / Whitenoise  
**Other Tools:**  
- `python-dotenv` for environment variables  
- `dj-database-url` for production DB parsing  
- `psycopg2-binary` for PostgreSQL adapter  

---

## 🧩 Entity Relationship Diagram (ERD)

![ERD Diagram](assets/ERD-CMS.png)

**Key Models:**
- **User** – built-in Django user model, linked to instructor profiles and student profiles
- **InstructorProfile** – extends `User` with an `is_instructor` flag  
- **Course** – belongs to an instructor; contains lessons  
- **Lesson** – belongs to a course; can be ordered by chapter number  
- **Enrollment** – connects students to their enrolled courses  

---

## 🚀 Installation Guide

### Prerequisites
- Python 
- PostgreSQL installed locally  
- Django Virtual environment

### Setup Steps

```bash
# 1️⃣ Create the repository
mkdir course-management-system
cd course-management-system
https://git.generalassemb.ly/mohammad-alshaer/Capstone-Course-Management-System/tree/main

# 2️⃣ Create and activate a virtual environment
python -m venv course-management-venv       # on Windows
source course-management-venv/Scripts/activate

# 3️⃣ Install dependencies
pip install django, psycopg2-binary, python-dotenv, gunicorn whitenoise dj-database-url

# 4️⃣ Create Django Project
django-admin startproject course_management_project .

# 5️⃣ Create Main Application
python manage.py startapp main_app

# 6️⃣ Configure environment variables
Create a `.env` file in the project root with:
DB_NAME=course_management_db  
DB_USER=postgres  
DB_PASSWORD= 🛂

# 7️⃣ Apply migrations and run the server
python manage.py makemigrations
python manage.py migrate
python manage.py runserver

#Django Set up Instructions Cheatsheet:
https://docs.google.com/document/d/1RBjpbDs7AX9sDOom-xrHYfx66TA1VzJ11jhU4EsC7dU/edit?tab=t.0
```

## 📖 User Stories

- As an **Instructor**, I can create and manage courses so I can teach students effectively.  
- As an **Instructor**, I can add lessons to my courses so students can follow structured material.  
- As an **Instructor**, I can view students enrolled in my courses to track participation. 
- As a **Student**, I can view available courses and enroll in them to begin learning.  
- As a **Student**, I can access lessons for my enrolled courses to study the material.  
- As a **Student**, I can unenroll from my own courses if I no longer wish to continue.   

---

## 🧠 Lessons Learned

- Strengthened understanding of **Django’s (Model-Template-View)** flow and database relationships.  
- Learned to apply **LoginRequiredMixin** and **UserPassesTestMixin** for permission control.  
- Improved **commit discipline**, committing after each feature or change.  
- Enhanced **CSS styling** and responsiveness skills.  
- Gained experience managing **environment variables** securely using `.env`.

---

## ⚡ Challenges Encountered & Solutions

| Challenge | Solution |
|------------|-----------|
| Ensuring instructors only access course creation and editing | Used `UserPassesTestMixin` with a custom `test_func()` checking `is_instructor` |
| Managing environment variables safely | Integrated `python-dotenv` and moved credentials into `.env` |
| Keeping the app responsive | Used modular CSS files with consistent color palette and media queries |
| Avoiding repetitive HTML | Used Django template inheritance through base.html |

---

## 🔮 Future Improvements

- Limit students to unenroll only from their own courses.  
- Implement search and filtering for courses and lessons. 
- Add student progress tracking per course.

---

## 🧑‍💻 Developers

**Mohammad AlShaer**  
Software Engineer · General Assembly Career Bridging Program Graduate  
GitHub: [github.com/mfshair01](https://github.com/mfshair01)

---

## 🪪 References

- https://docs.djangoproject.com/en/5.2/
- https://gist.github.com/rxaviers/7360908
- https://fonts.google.com
- https://thecodebuzz.com
- https://www.atlassian.com/agile/project-management/user-stories
- https://dbdiagram.io/home
- https://stackoverflow.com/

