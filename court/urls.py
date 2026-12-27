from django.urls import path

from court import views

urlpatterns = [
    path("sport-types/", views.SportTypeListView.as_view()),
    path("sport-types/<int:pk>/", views.SportTypeDestroyUpdateView.as_view()),
    path("courts/", views.CourtListCreateView.as_view()),
    path("courts/<int:pk>/", views.CourtDetailView.as_view()),
    path("courts/<int:court_id>/reviews/", views.ReviewListCourtView.as_view()),
    path("reviews/<int:pk>/", views.ReviewDetailCourtView.as_view()),
]
