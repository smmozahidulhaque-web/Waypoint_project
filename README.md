# Waypoint

## Setup

1. Create a virtual environment:

```bash
python -m venv env
```

2. Activate it:

```bash
env\Scripts\activate
```

3. Install dependencies:

```bash
pip install -r requirements.txt
```

4. Apply migrations:

```bash
python manage.py migrate
```

5. Run the development server:

```bash
python manage.py runserver
```

Visit http://127.0.0.1:8000/