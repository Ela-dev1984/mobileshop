from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path("search/<str:name_model>/",views.search,name="search"),
]