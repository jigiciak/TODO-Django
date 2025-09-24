# TODO-Django

[![Python](https://img.shields.io/badge/python-3.7%2B-blue)](https://www.python.org/)
[![Django](https://img.shields.io/badge/django-3.2%2B-green)](https://www.djangoproject.com/)
[![License](https://img.shields.io/badge/license-MIT-lightgrey)](LICENSE)

A simple and clean **to-do list application** built using Django. This project provides an intuitive interface for managing tasks, with features like adding, editing, and deleting tasks.

## Features

- **Task Management**: Add, edit, and delete tasks (with tags).
- **User Authentication**: Secure login and registration system.
- **Persistent Storage**: Uses SQLite database for data storage.

## TODO

- **Google Calendar** integration
- **Dashboard** with daily/weekly/monthly summary

## Installation

### Prerequisites

- Python 3.7 or higher
- pip (Python package manager)

### Steps

1. **Clone the repository**:

```bash
git clone https://github.com/jigiciak/TODO-Django.git
cd TODO-Django
```

2. **Create a virtual environment**:

```bash
python -m venv venv
source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
```

3. **Install dependencies**:

```bash
pip install -r requirements.txt
```

4. **Apply migrations**:

```bash
python manage.py migrate
```

5. **Create a superuser** (for admin access):

```bash
python manage.py createsuperuser
```

6. **Run the development server**:

```bash
python manage.py runserver
```

7. **Access the app**:

Open [http://127.0.0.1:8000](http://127.0.0.1:8000) in your browser.

## Usage

- Register a new account or log in.
- Add new tasks to your to-do list.
- Mark tasks as complete or delete them.
- Edit tasks as needed.

## Contributing

Contributions are welcome! Please:

1. Fork the repository.
2. Create a new branch (`git checkout -b feature/your-feature`).
3. Commit your changes (`git commit -am 'Add new feature'`).
4. Push to the branch (`git push origin feature/your-feature`).
5. Open a Pull Request.

## License

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for details.

## Acknowledgements

- [Django Documentation](https://docs.djangoproject.com/)
- Inspired by simple to-do apps tutorials and Django CRUD examples.
