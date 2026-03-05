from django import forms
from .models import Article

class GetPostForm(forms.Form):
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

class SetPostForm(forms.ModelForm):
    class Meta:
        model = Article
        fields = ['title', 'body'] # Campos que el usuario llenará