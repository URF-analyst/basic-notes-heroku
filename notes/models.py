from django.db import models
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
from ckeditor.fields import RichTextField

from django_dropbox_storage.storage import DropboxStorage

DROPBOX_STORAGE = DropboxStorage()

# Create your models here.
def validate_image(image):
    
    file_size = image.file.size
    limit_kb = 2500
    if file_size > limit_kb * 1024:
        raise ValidationError("Max size of file is %s KB" % limit_kb)

class PublishedManager(models.Manager):
    def get_queryset(self):
        return super().get_queryset().filter(status='published')

class Notes(models.Model):
    STATUS_CHOICES = (('draft', 'Draft'),('published', 'Published'),)
    title = models.CharField(max_length=63,unique_for_date='created')
    slug = models.SlugField(max_length=250,null=True,unique_for_date='created')
    '''
    image = models.ImageField(upload_to="static/images/",  validators=[validate_image],
                                blank = True,null=True,default= 'static/default.png') 
                                # media/default.png'
    '''
    image = models.ImageField(upload_to='media', storage=DROPBOX_STORAGE,
                               validators=[validate_image],
                                blank = True,null=True,)
    content = RichTextField(max_length=10000,null=True) # roughly 1500-2000 words

    author = models.ForeignKey(User,
                              on_delete=models.CASCADE,
                              related_name='articles')

    created = models.DateTimeField(auto_now_add=True, null=True, blank=True)
    updated = models.DateTimeField(auto_now=True)
    status = models.CharField(max_length=10,
                              choices=STATUS_CHOICES,
                              default='draft')
    
    objects = models.Manager() # default manager.
    published = PublishedManager() # custom manager.

    def __str__(self):
        return self.title
    class Meta:
        ordering = ('-created',)
    

class Comment(models.Model):
    Commentor = models.CharField(max_length=30)
    com_mail = models.EmailField(max_length = 63)
    comment_text = models.TextField(null=True)
    created = models.DateTimeField(null=True, blank=True,auto_now=True)
    blog = models.ForeignKey(Notes, on_delete=models.CASCADE)
    ratings = models.BooleanField(default=False,blank=True)
    hideIt = models.BooleanField(default=False,blank=True)
     
    def __str__(self):
        return f"Comment by : {self.Commentor} (name)"
    def number_of_likes(self):
        return self.likes.count()
'''
class Portfolios(models.Model):
    pic = models.ImageField(upload_to="static/images/",  validators=[validate_image],
                                blank = True,null=True) 
    Name = models.CharField(max_length=39)
    Philosophy = models.TextField(null=True) 
    Resume = RichTextField(null=True)
    Goals = models.TextField(null=True)
    Skills = RichTextField(null=True)
    works = RichTextField(null=True)
    def __str__(self):
        return self.Name
'''
