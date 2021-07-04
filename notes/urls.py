
from django.urls import path
from django.conf.urls import url
from . import views
 
urlpatterns = [
    path('',views.info,name='info'),
    path('portfolio/',views.portfolio,name='portfolio'),
    path('<int:id>/', views.singleView, name='single'),
    path('PaaS/sign_up/',views.sign_up,name="sign-up"),
    path('<int:pk>/delete/', views.DeleteUser.as_view(), name='delete_user'),
]