from django.shortcuts import render
from catalog.models import Product

def home(request):
    hits = Product.objects.filter(is_hit=True)
    return render(request, template_name='home.html', context={'hits': hits})
