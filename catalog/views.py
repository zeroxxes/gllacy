from django.shortcuts import render
from .models import Product
from forms.forms import FilterForm

def catalog(request):
    if request.method == 'GET':
        products = Product.objects.all()
        form = FilterForm(request.GET)
        if form.is_valid():
            if form.cleaned_data['fat']:
                fat_value = form.cleaned_data['fat']
                if fat_value == 'zero':
                    products = products.filter(fat=0)
                if fat_value == 'to_ten':
                    products = products.filter(fat__lte=10)
                if fat_value == 'to_thirty':
                    products = products.filter(fat__lte=30)
                if fat_value == 'above_thirty':
                    products = products.filter(fat__gte=30)

            if form.cleaned_data['min_price']:
                min_price_value = form.cleaned_data['min_price']
                products = products.filter(price__gte=min_price_value)
            if form.cleaned_data['max_price']:
                max_price_value = form.cleaned_data['max_price']
                products = products.filter(price__lte=max_price_value)

            if form.cleaned_data['fillers']:
                selected_fillers = form.cleaned_data['fillers']
                products = products.filter(fillers__name__in=selected_fillers).distinct()
        return render(request, template_name='catalog.html', context={'products': products})