from django.urls import path
from .import views
from django.contrib.auth import views as auth_view
from .forms import LoginForm

app_name = 'user'

urlpatterns = [
    path('signup/', views.signup, name='signup'),
    path('login/', auth_view.LoginView.as_view(template_name='login.html', authentication_form=LoginForm), name='login'),
    path('logout/', auth_view.LogoutView.as_view(), name='logout'),
]
