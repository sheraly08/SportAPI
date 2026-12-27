from drf_spectacular.utils import extend_schema
from rest_framework.generics import RetrieveAPIView
from rest_framework.permissions import AllowAny, IsAuthenticated
from rest_framework.response import Response
from rest_framework.views import APIView

from user import serializers
from user.models import User


class RegistrationView(APIView):
    permission_classes = [AllowAny]

    @extend_schema(
        request=serializers.RegistrationValidate,
        responses=serializers.RegistrationValidate,
    )
    def post(self, request):
        serializer = serializers.RegistrationValidate(data=request.data)
        serializer.is_valid(raise_exception=True)

        email = serializer.validated_data["email"]
        first_name = serializer.validated_data["first_name"]
        password = serializer.validated_data["password"]

        user = User.objects.create_user(
            email=email, password=password, first_name=first_name
        )

        return Response(data=serializers.RegistrationValidate(user).data)


class ProfileView(RetrieveAPIView):
    permission_classes = [IsAuthenticated]
    serializer_class = serializers.ProfileSerializer

    def get_object(self):
        return self.request.user
