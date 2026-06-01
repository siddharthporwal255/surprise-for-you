from django.urls import path
from . import views

urlpatterns = [
    path('send-yes', views.send_yes, name='send_yes'),
    path('send-no', views.send_no, name='send_no'),
]
