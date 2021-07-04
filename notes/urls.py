
from django.urls import path
from django.conf.urls import url
from . import views
 
urlpatterns = [
    path('',views.info,name='info'),
    path('portfolio/',views.portfolio,name='portfolio'),
    path('<int:id>/', views.singleView, name='single'),
    path('PaaS/sign_up/',views.sign_up,name="sign-up"),
    path('PaaS/delete/', views.DeleteUser.as_view(template_name='registration/delete.html'), name='account_delete'),
]