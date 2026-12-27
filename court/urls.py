from django.urls import  path
from court import  views

urlpatterns = [
    path("", views.SportTypeListView.as_view()),
    path("<int:pk>/", views.SportTypeDestroyUpdateView.as_view()),
]