from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model

class RegisterForm(UserCreationForm):
    class Meta:
        model = get_user_model()
        # Automáticamente añade username, password 1 y password 2
        fields = ['username'] # Campos inferidos; las contraseñas se incluyen por defecto.