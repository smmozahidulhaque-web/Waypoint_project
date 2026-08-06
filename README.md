# Waypoint

Waypoint is a Django trail catalog and trip-planning application developed as part of the Humber College Application Programming course.

## Features

- Trail catalog
- Trail reporting form
- Search page
- Django Admin
- Park and Trail relationship
- Object-oriented domain engine

## Requirements

- Python 3.14
- Django 4.2.23

## Installation

```bash
git clone <repository-url>
cd Waypoint_project
python -m venv env
```

Activate the virtual environment.

### Windows

```bash
env\Scripts\activate
```

Install packages:

```bash
pip install -r requirements.txt
```

Apply migrations:

```bash
python manage.py migrate
```

Create an admin account:

```bash
python manage.py createsuperuser
```

Run:

```bash
python manage.py runserver
```

Visit:

```
http://127.0.0.1:8000/
```

## Tests

```bash
python manage.py test
```

## Screenshots

- Catalog page
- Django Admin