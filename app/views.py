# from django.http import HttpResponse
from django.db.models import Q
from django.shortcuts import render, redirect, get_object_or_404
from django.urls import reverse
from django.contrib import messages

from .models import Article
from .forms import SetArticleForm, GetArticleForm

# Create your views here.
def index(request):
    # return HttpResponse("Hola Mundo!")
    # template = "app/pages/index.html"
    # return render(request, template)
    return render(request, 'app/pages/index.html') # Renderiza la plantilla

def list(request):
    articles = Article.objects.all() # Obtenemos todos los articles de la BD [37]
    context = {'articles': articles} # Diccionario de contexto para enviar al HTML [37]
    return render(request, 'app/pages/list.html', context) # Renderiza la plantilla

# Vista de detalle para un article específico [38]
def detail(request, article_pk):
    # Obtiene el article usando su Primary Key (pk), si no existe lanza un error 404 [38, 40]
    article = get_object_or_404(Article, pk=article_pk) 
    context = {'article': article}
    return render(request, 'app/pages/detail.html', context)

def read(request):
    form = GetArticleForm(request.GET)
    articles = Article.objects.all()
    if form.is_valid():
        data = form.cleaned_data
        query = Q()
        filters = {}
        
        # OR
        read = (data["query"] or "").strip()
        if read:
            query &= Q(title__icontains=read) | Q(body__icontains=read)
            articles = articles.filter(Q(title__icontains=read) | Q(body__icontains=read))
        if data["title"]:
            filters["title__icontains"] = data["title"]
        if data["body"]:
            filters["body__icontains"] = data["body"]
        if data["created_from"]:
            filters["created_at__gte"] = data["created_from"]
        if data["created_to"]:
            filters["created_at__lte"] = data["created_to"]
        if filters:
            articles = articles.filter(query, **filters)
    context = {"form": form, "articles": articles}
    template = "app/pages/read.html"
    return render(request, template, context)

def create(request):
    if request.method == 'POST':
        # Si el usuario envió el formulario
        form = SetArticleForm(request.POST)
        if form.is_valid():
            form.save() # Guarda en la base de datos
            messages.success(request, 'El artículo ha sido publicado exitosamente.')
            return redirect(reverse('app:list')) # Redirige para evitar envíos duplicados
        else:
            messages.error(request, 'Los datos ingresados no cumplen con los requisitos.')
    else:
        # Si el usuario solo está viendo la página (GET)
        form = SetArticleForm()
        
    return render(request, 'app/pages/create.html', {'form': form})

def update(request, article_pk):
    article = get_object_or_404(Article, pk=article_pk)

    if request.method == "POST":
        form = SetArticleForm(request.POST, instance=article)
        if form.is_valid():
            article = form.save()
            messages.success(request, "El artículo ha sido editado exitosamente")
            view_url = "app:detail"
            context_url = {"article_pk": article_pk}
            url = reverse(view_url, kwargs=context_url)
            return redirect(url)
        else:
            messages.error(request, "Los datos ingresados no cumplen con los requisitos de formato.")
    else:
        # 4. Método GET: Cargar datos de la base de datos
        form = SetArticleForm(instance = article)
    
    context = {'form': form, 'article': article}
    return render(request, 'app/pages/update.html', context)

def delete(request, article_pk):
    article = get_object_or_404(Article, pk=article_pk)
    
    if request.method == 'POST':
        article.delete()
        messages.success(request, "El artículo ha sido eliminado exitosamente.")
        return redirect(reverse('app:list'))
        
    context = {'article': article}
    return render(request, 'app/pages/delete.html', context)