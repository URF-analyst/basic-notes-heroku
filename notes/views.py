from django.shortcuts import render,redirect
from django.http import Http404
from django.core.paginator import Paginator,PageNotAnInteger, EmptyPage
from .models import Notes,Comment
from .forms import CommentForm,NewUserForm

from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib import messages #import messages
from django.contrib.auth.models import Group
from django.views.generic.edit import FormView
from django_email_verification import send_email

import json
import urllib
from django.conf import settings


# Create your views here.
def info(request):
    
    data = Notes.objects.all()
    paginator = Paginator(data,2) # Show 2 contacts per page.
    pageNum = request.GET.get('page')
    #page_obj = paginator.page(page_number)
    
    try:
        page_obj = paginator.page(pageNum)
    except PageNotAnInteger:
            # If page is not an integer deliver the first page
        page_obj = paginator.page(1)
    except EmptyPage:
        # If page is out of range deliver last page of results
        page_obj = paginator.page(paginator.num_pages)
    
    context = {
        #'data':data,
        'data': page_obj,
        'pageNum':pageNum,
    }
    
    return render(request, 'info.html', context)

def singleView(request, id):
    try:
        single = Notes.objects.get(id=id)
        comments = Comment.objects.filter(blog = single,hideIt = False)

    except Notes.DoesNotExist:
        raise Http404('Data does not exist')

    if request.method == 'POST':
        form = CommentForm(request.POST)
        if form.is_valid():
            Comments = Comment(
            Commentor= form.cleaned_data['your_name'],
            com_mail = form.cleaned_data['your_mail'],
            created = form.cleaned_data['created'],
            comment_text=form.cleaned_data['comment_text'],
            blog=single )
            Comments.save()
            return redirect(f'/{id}')
    else:
        form = CommentForm()
 
    context = {
            'data':single ,
            'form':form,
            'comments':comments,
        }
    return render(request, 'single.html',context)

#logins 
@login_required
def index(request):
    return redirect(request,'login')

def sign_up(request):
    context = {}
    form = NewUserForm(request.POST or None)
    if request.method == "POST":
        if form.is_valid():
            ''' Begin reCAPTCHA validation '''
            recaptcha_response = request.POST.get('g-recaptcha-response')
            url = 'https://www.google.com/recaptcha/api/siteverify'
            values = {
                'secret': settings.GOOGLE_RECAPTCHA_SECRET_KEY,
                'response': recaptcha_response
            }
            data = urllib.parse.urlencode(values).encode()
            req =  urllib.request.Request(url, data=data)
            response = urllib.request.urlopen(req)
            result = json.loads(response.read().decode())
            ''' End reCAPTCHA validation '''

            if result['success']:
        
                user = form.save(commit=False)
                user.is_active = False
                
                send_email(user)
                # add something to validate email response
                user.save()
                login(request,user)
                group = Group.objects.get(name='viewers')
                user.groups.add(group)
                messages.success(request, "Registration successful." )
           
            
            return redirect('login')
        else:
            messages.error(request, "Unsuccessful registration. Invalid information.")
    context['sign_up_form']=form
    return render(request,'registration/sign_up.html',context)