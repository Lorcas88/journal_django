from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth import get_user_model
from django import forms
from .models import Article

class GetArticleForm(forms.Form):
    query = forms.CharField(required=False, label="Buscar publicación por título o contenido")
    title = forms.CharField(required=False, label="Buscar publicación por título")
    body = forms.CharField(required=False, label="Buscar publicación por contenido")
    created_from = forms.DateTimeField(
        required=False, 
        input_formats=["%Y-%m-%dT%H:%M"], 
        widget=forms.DateTimeInput(attrs={"type": "datetime-local"})
    )
    created_to = forms.DateField(
        required=False, 
        input_formats=["%Y-%m-%dT%H:%M"], 
        widget=forms.DateTimeInput(attrs={"type": "datetime-local"})
    )

class SetArticleForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['title', 'body'] # Campos que el usuario llenará