from django.shortcuts import render,redirect
from .models import Notes

# Create your views here.
def info(request):
    
    data = Notes.objects.all()
    context = {
        'dta':data,
    }
    
    return render(request, 'info.html', context)