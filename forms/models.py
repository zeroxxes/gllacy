from django.db import models


class Email(models.Model):
    email = models.EmailField()

class Help(models.Model):
    name = models.CharField()
    email = models.EmailField()
    text = models.CharField()
