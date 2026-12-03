from django.urls import path
from . import views

urlpatterns = [
    # for cookie
    # path('', views.home),
    # path('get/', views.get_cookie),
    # path('del/', views.delete_cookie),
    
    # for session
    path('', views.set_session),
    path('get/', views.get_session),
    path('del/', views.delete_session),
]
