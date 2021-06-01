from django.contrib import admin
from django.contrib.admin.sites import NotRegistered
from .models import Comment, Notes
#admin.site.register(Notes)
# Register your models here.
@admin.register(Notes)
class ArticleAdmin(admin.ModelAdmin):
    date_hierarchy = 'updated'
    ordering = ('status', 'created')
    list_display = ('title', 'author', 'status','created')
    list_filter = ('status', 'created', 'author')
    search_fields = ('title', 'content')
    prepopulated_fields = {'slug': ('title',)}

admin.site.register(Comment)