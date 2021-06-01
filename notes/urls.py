
from django.urls import path
from . import views
 
urlpatterns = [
    path('',views.info,name='info'),
    path('<int:id>/', views.singleView, name='single'),
]