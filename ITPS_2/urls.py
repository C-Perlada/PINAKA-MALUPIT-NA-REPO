
from django.urls import path
from . import views

app_name = 'ITPS_2'

urlpatterns = [
    path('', views.profile_page, name='profile'),
]
