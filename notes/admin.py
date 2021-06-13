from django.contrib import admin
from .models import Comment, Notes
#admin.site.register(Notes)
# Register your models here.
@admin.register(Notes)
class ArticleAdmin(admin.ModelAdmin):
    date_hierarchy = 'created'
    ordering = ('status', 'created','updated')
    list_display = ('title', 'author', 'status','created')
    list_filter = ('status', 'created', 'author')
    search_fields = ('title', 'content')
    prepopulated_fields = {'slug': ('title',)}

#admin.site.register(Comment)
@admin.register(Comment)
class NotesAdmin (admin.ModelAdmin):
    date_hierarchy = 'created'
    ordering = ('Commentor', 'created','hideIt','blog')
    list_display = ('Commentor', 'created','hideIt','blog')
    list_filter = ('hideIt','blog')
    search_fields = ('comment_text', 'com_mail','Commentor', 'blog')