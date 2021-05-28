from django.contrib import admin
from django.contrib.admin.sites import NotRegistered
from .models import Notes
admin.site.register(Notes)
# Register your models here.
