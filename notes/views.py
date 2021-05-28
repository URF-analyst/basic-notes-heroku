from django.shortcuts import render,redirect

# Create your views here.
def info(request):
    '''
    data = NoteShow.objects.all()

    context = {
        'data':data,
    }
    '''
    return render(request, 'info.html', {})