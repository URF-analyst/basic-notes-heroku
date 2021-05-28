from django.shortcuts import render,redirect
from .models import Notes
from django.core.paginator import Paginator
# Create your views here.
def info(request):
    
    data = Notes.objects.all()
    paginator = Paginator(data,9) # Show 9 contacts per page.
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    context = {
        'data':data,
        'page_obj': page_obj,
    }
    
    return render(request, 'info.html', context)