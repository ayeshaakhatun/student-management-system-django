# Student Management System (Django)

A simple CRUD (Create, Read, Update, Delete) web application built with **Python**, **Django**, **SQLite**, **HTML**, and **Bootstrap 5**.

## Model Fields (`Student`)
- `name` (`CharField`)
- `email` (`EmailField`)
- `age` (`IntegerField`)
- `department` (`CharField`)

## Features
- **Create:** Add a new student via an HTML form.
- **Read:** View all students in a Bootstrap table.
- **Update:** Edit an existing student's details.
- **Delete:** Confirm and remove a student record from SQLite.

## Setup & Run (Windows CMD)

```cmd
python -m venv venv
venv\Scripts\activate.bat
pip install -r requirements.txt
python manage.py makemigrations
python manage.py migrate
python manage.py runserver