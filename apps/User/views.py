from django.urls import reverse_lazy
from django.views.generic import TemplateView, CreateView
from django.contrib.auth.views import LoginView, LogoutView
from django.contrib.auth.mixins import LoginRequiredMixin

from .forms import SignupForm, LoginForm

class HomeView(LoginRequiredMixin, TemplateView):
    template_name = "registration/home.html"
    # login_url = reverse_lazy("login")

class SignupView(CreateView):
    template_name = "registration/signup.html"
    form_class = SignupForm
    success_url = reverse_lazy("login")

class LoginUserView(LoginView):
    template_name = "registration/login.html"
    authentication_form = LoginForm

class LogoutUserView(LogoutView):
    next_page = 'login'
    allow_get = True



