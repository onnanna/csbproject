from django.contrib.auth.views import LogoutView, LoginView
from django.urls import path

from . import views

urlpatterns = [
    path("register/", views.register, name="register"),
    path("login/", LoginView.as_view(template_name="login.html"), name="login"),
    path("logout/", LogoutView.as_view(next_page="/login/"), name="logout"),
    path("add/", views.add_task, name="add_task"),
    path("<int:user_id>/", views.user_tasks, name="user_tasks"),
    path("", views.index, name="index"),
]