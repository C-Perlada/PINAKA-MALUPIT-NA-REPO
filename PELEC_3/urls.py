from django.urls import path
from . import views

app_name = 'PELEC_3'

urlpatterns = [
    path('', views.student_list, name='student_list'),
    path('profile/', views.student_profile, name='student_profile'),
]