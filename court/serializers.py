from rest_framework import serializers

from court.models import Court, Review, SportType
from user.models import User


class SportTypeSerializer(serializers.ModelSerializer):
    class Meta:
        model = SportType
        fields = ["id", "name"]


class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "first_name"]


class CourtListSerializer(serializers.ModelSerializer):
    sport_type = SportTypeSerializer()
    owner = UserSerializer()

    class Meta:
        model = Court
        fields = ["id", "name", "price", "sport_type", "owner"]


class CourtValidate(serializers.ModelSerializer):
    class Meta:
        model = Court
        fields = ["name", "description", "address", "price", "sport_type"]


class CourtDetailSerializer(serializers.ModelSerializer):
    sport_type = SportTypeSerializer()
    owner = UserSerializer()

    class Meta:
        model = Court
        fields = [
            "id",
            "name",
            "description",
            "address",
            "price",
            "sport_type",
            "owner",
        ]


class CourtUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Court
        fields = ["name", "description", "address", "price", "sport_type"]


class ReviewSerializer(serializers.ModelSerializer):
    owner = UserSerializer(read_only=True)

    class Meta:
        model = Review
        fields = ["id", "text", "rate",  "owner", "created_at"]
        read_only_fields = ["id", "created_at"]
