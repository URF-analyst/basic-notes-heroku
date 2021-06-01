from django.shortcuts import render,redirect
from django.http import Http404
from .models import Notes,Comment
from .forms import CommentForm

# Create your views here.
def info(request):
    
    data = Notes.objects.all()
    context = {
        'data':data,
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
