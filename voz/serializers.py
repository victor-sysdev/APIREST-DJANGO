from rest_framework import serializers
from .models import Voz

class VozSerializer(serializers.ModelSerializer):

    class Meta:
        model = Voz
        fields = '__all__'