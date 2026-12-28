from django.contrib import admin
from .models import *
# Register your model

admin.site.register([Picture,Social,filial])
# admin.site.register(Social)
admin.site.register(About)
