from django.urls import path
from .views import VozCreateView

urlpatterns = [
    path('', VozCreateView.as_view(), name='inserir-ruido'),
]