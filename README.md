# Cyber Security Base Project 1

This web application demonstrates five security flaws from OWASP Top10 list that are
- Broken Access Control
- Cryptographic Failure
- Injection
- Indentification and Authentication Failure
- Security Logging and Monitoring failure


# Installation

Requirements:
- Python3
- Django
- SQLite 3

Clone the reposity:
```bash
git clone git@github.com:onnanna/csbproject.git
```
Go to the repository:
```bash
cd csbproject
```
Create and activate virtual environment:
```bash
python3 -m venv venv
source venv/bin/activate 
```
Install Django:
```bash
python3 -m pip install django
```
Implement database migrations:
```bash
python3 manage.py migrate
```
Start the development server:
```bash
python3 manage.py runserver
```
Admin account can be added:
```bash
python3 manage.py createsuperuser
```
