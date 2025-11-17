from django import forms

class NewsLetterForm(forms.Form):
    email = forms.EmailField()

class HelpForm(forms.Form):
    name = forms.CharField()
    email = forms.EmailField()
    text = forms.CharField()

class SearchForm(forms.Form):
    text = forms.CharField(max_length=200)

class FilterForm(forms.Form):
    FILLER_CHOICES = [
        ('chocolate', 'Шоколадные'),
        ('sugar_sprinkles', 'Сахарные присыпки'),
        ('fruits', 'Фрукты'),
        ('syrups', 'Сиропы'),
        ('jams', 'Джемы'),
    ]
    fat = forms.CharField(max_length=25, required=False)
    min_price = forms.FloatField(required=False)
    max_price = forms.FloatField(required=False)
    fillers = forms.MultipleChoiceField(choices=FILLER_CHOICES, required=False)