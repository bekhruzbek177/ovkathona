from django.urls import path
from .views import *
from django.conf import settings
from django.conf.urls.static import static
from .views import *




urlpatterns=[
    path('archive1/',archive),
    path('contact1/',contact),
    path('index1/',index),
    path('singel1/',single),
    path('static1/',static),
]
