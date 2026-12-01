from rest_framework import generics
from .models import Voz
from .serializers import VozSerializer


class VozCreateView(generics.ListCreateAPIView):
    queryset = Voz.objects.all()
    serializer_class = VozSerializer