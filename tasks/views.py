from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from django.shortcuts import redirect, render
from django.db import connection
from .models import Task

# fix for flaw 4
# from django.contrib.auth.password_validation import validate_password
# from django.core.exceptions import ValidationError

# fix for flaw 5
# from django.dispatch import receiver
# from django.contrib.auth.signals import user_login_failed
# import logging
# logger = logging.getLogger(__name__)

# @receiver(user_login_failed)
# def login_failed(sender, request, **kwargs):
#    logger.info("login failed")

@login_required
def add_task(request):
    if request.method != "POST":
        return redirect("index")

    task_text = request.POST.get("task_text", "").strip()
    if task_text:
        with connection.cursor() as cursor:
            cursor.execute(
                f"INSERT INTO tasks_task (task_text, owner_id) VALUES ('{task_text}', {request.user.id})"
            )

#        logger.info("task created")   # flaw 5
# flaw 3: inserts users input directly to SQL query, Injection
# fix:
#        Task.objects.create(owner=request.user, task_text=task_text)

    return redirect("index")


@login_required
def index(request):
    return redirect("user_tasks", user_id=request.user.id)


@login_required
def user_tasks(request, user_id):
# flaw 1: allows user that is logged in to see other users tasks, Broken Access Control
# fix: 
#    if user_id != request.user.id:
#       return redirect("user_tasks", user_id=request.user.id)

    tasks = Task.objects.filter(owner=user_id)
#    logger.info("login success") flaw 5
    return render(request, "index.html", {"tasks": tasks})


def register(request):
    errors = {}
    username = ""

    if request.method == "POST":
        username = request.POST.get("username", "").strip()
        password = request.POST.get("password", "")

        if not username:
            errors["username"] = ["Username is missing"]

        elif username in User.objects.values_list("username", flat=True):
            errors["username"] = ["Username is already taken"]

        if not password:
            errors["password"] = ["Password is missing"]

# flaw 4: allows weak and short passwords, Identification and Authentication Failure
# fix:
#        try:
#            validate_password(password, user=User(username=username))
#        except ValidationError as error:
#            errors["password"] = error.messages

        if not errors:
            User.objects.create_user(username=username, password=password)
#            logger.info("user created")   # flaw 5
            return redirect("login")

    return render(request, "register.html", {"errors": errors, "username": username})
