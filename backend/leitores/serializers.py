from rest_framework import serializers
from .models import Leitor


class LeitorSerializer(serializers.ModelSerializer):
    senha = serializers.CharField(write_only=True, max_length=128)

    class Meta:
        model = Leitor
        fields = ['id', 'nome', 'email', 'senha', 'data_cadastro']
        extra_kwargs = {
            'data_cadastro': {'read_only': True},
        }
