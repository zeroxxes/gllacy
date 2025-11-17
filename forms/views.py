from django.shortcuts import render, redirect
from .forms import NewsLetterForm, HelpForm, SearchForm
from .models import Email, Help
from catalog.views import Product

def newsletter(request):
    if request.method == 'POST':
        # print(request.POST['email'])
        form = NewsLetterForm(request.POST)
        if form.is_valid():
            user_email = form.cleaned_data['email']
            new_email = Email()
            new_email.email = user_email
            new_email.save()
            return redirect('ty_url')
        else:
            return redirect('home_url')


def ty(request):
    return render(request, 'ty.html')


def helpletter(request):
    if request.method == 'POST':
        form = HelpForm(request.POST)
        if form.is_valid():
            user_name = form.cleaned_data['name']
            user_email = form.cleaned_data['email']
            user_text = form.cleaned_data['text']
            help = Help()
            help.name = user_name
            help.email = user_email
            help.text = user_text
            help.save()
            return redirect('home_url')
        else:
            return redirect('catalog_url')

def search(request):
    if request.method == 'GET':
        form = SearchForm(request.GET)
        if form.is_valid():
            search_value = form.cleaned_data['text']
            products = Product.objects.filter(name__icontains=search_value)
            return render(request, template_name='catalog.html', context={'products': products})
    else:
        referer = request.META.get('HTTP_REFERER')
        return redirect(referer)