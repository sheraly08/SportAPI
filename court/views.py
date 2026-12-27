from django.db.models import QuerySet
from django_filters.rest_framework import DjangoFilterBackend
from rest_framework.exceptions import ValidationError
from rest_framework.filters import SearchFilter, OrderingFilter
from rest_framework.generics import (
    ListCreateAPIView,
    RetrieveUpdateDestroyAPIView, get_object_or_404)

from rest_framework.pagination import PageNumberPagination

from rest_framework.permissions import  IsAuthenticatedOrReadOnly


from court.models import Court, Review

from court import serializers
from court.models import SportType
from common.permissions import IsAdminOrReadOnly, IsAuthenticatedOrOwner



class SportTypeListView(ListCreateAPIView):
    permission_classes = [IsAdminOrReadOnly]
    queryset = SportType.objects.all()
    serializer_class = serializers.SportTypeSerializer



class SportTypeDestroyUpdateView(RetrieveUpdateDestroyAPIView):
    queryset = SportType.objects.all()
    permission_classes = [IsAdminOrReadOnly]
    serializer_class = serializers.SportTypeSerializer

class PageCourt(PageNumberPagination):
    page_size = 10


class CourtListCreateView(ListCreateAPIView):
    permission_classes = [IsAuthenticatedOrReadOnly]
    queryset = Court.objects.select_related("sport_type", "owner")
    filter_backends = [SearchFilter, OrderingFilter, DjangoFilterBackend]
    search_fields = ["name"]
    filterset_fields = ["sport_type"]
    pagination_class = PageCourt
    ordering = ["id"]


    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)



    def get_serializer_class(self):
        if self.request.method == "GET":
            return serializers.CourtListSerializer
        return serializers.CourtValidate


class CourtDetailView(RetrieveUpdateDestroyAPIView):
    queryset = Court.objects.select_related("sport_type", "owner")
    permission_classes = [IsAuthenticatedOrOwner]

    def get_serializer_class(self):
        if self.request.method == "GET":
            return serializers.CourtDetailSerializer
        return serializers.CourtUpdateSerializer


class ReviewListCourtView(ListCreateAPIView):
    permission_classes = [IsAuthenticatedOrReadOnly]
    serializer_class = serializers.ReviewSerializer

    def get_court(self):
        return get_object_or_404(Court, pk=self.kwargs["court_id"])


    def get_queryset(self):
        return Review.objects.filter(court=self.get_court()).select_related("owner").order_by("-id")\


    def perform_create(self, serializer):
        court = get_object_or_404(Court, pk=self.kwargs["pk"])
        if Review.objects.filter(court=court, owner=self.request.user).exists():
            raise ValidationError("Вы уже оставляли отзыв")
        serializer.save(owner=self.request.user, court=court)


class ReviewDetailCourtView(RetrieveUpdateDestroyAPIView):
    permission_classes = [IsAuthenticatedOrOwner]
    serializer_class = serializers.ReviewSerializer
    queryset = Review.objects.select_related("owner", "court").all()
































