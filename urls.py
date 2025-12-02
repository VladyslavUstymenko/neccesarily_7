from django.urls import path
from . import views

urlpatterns = [
    path('install/', views.install_data),
    path('duikt_page_Ustymenko/', views.show_page),
]