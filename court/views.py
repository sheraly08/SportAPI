from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.permissions import IsAdminUser
from rest_framework.response import Response
from court import serializers
from court.models import SportType
from common.permissions import IsAdminOrReadOnly
from rest_framework import status


class SportTypeListView(ListCreateAPIView):
    permission_classes = [IsAdminOrReadOnly]
    queryset = SportType.objects.filter(is_deleted=False)
    serializer_class = serializers.SportTypeSerializer


class SportTypeDestroyUpdateView(RetrieveUpdateDestroyAPIView):
    queryset = SportType.objects.filter(is_deleted=False)
    permission_classes = [IsAdminUser]
    serializer_class = serializers.SportTypeSerializer

    def destroy(self, request, *args, **kwargs):
        instance = self.get_object()
        instance.is_deleted = True
        instance.save(update_fields=["is_deleted"])
        return Response(status=status.HTTP_204_NO_CONTENT)





