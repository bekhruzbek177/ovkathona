from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from .models import *



def contact( request):
   
   
   return render(request,'contact.html',{'social':Social.objects.all(),'Filial':filial.objects.all()})


def index(request):
    about = About.objects.first()

    return render(request, 'index.html', {
        'about': about
    })

def single (request):
   return render(request,'single.html')    

def static (request):
   return render(request,'static.html')    

def archive (request):
   context ={
      'Post':Picture.objects.all(),
   }
   return render(request,'archive.html',context) 