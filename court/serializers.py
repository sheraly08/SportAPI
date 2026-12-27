from rest_framework import serializers
from court.models import SportType

class SportTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = SportType
        fields = ["id", "name"]

