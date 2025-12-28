from django.urls import path
from .views import (
    ComplaintCreateAPIView,
    UserComplaintListAPIView,
    ComplaintDetailAPIView,
    AdminComplaintListAPIView,
    AdminComplaintReviewAPIView
)

urlpatterns = [
    path('create/', ComplaintCreateAPIView.as_view()),
    path('my/', UserComplaintListAPIView.as_view()),
    path('<int:pk>/', ComplaintDetailAPIView.as_view()),

    path('admin/all/', AdminComplaintListAPIView.as_view()),
    path('admin/review/<int:pk>/', AdminComplaintReviewAPIView.as_view()),
]
