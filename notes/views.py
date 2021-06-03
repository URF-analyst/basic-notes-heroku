from django.shortcuts import render,redirect
from django.http import Http404
from django.core.paginator import Paginator,PageNotAnInteger, EmptyPage
from .models import Notes,Comment
from .forms import CommentForm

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
