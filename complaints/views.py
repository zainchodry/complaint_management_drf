from rest_framework import generics, status
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from .models import Complaint
from .serializers import (
    ComplaintCreateSerializer,
    ComplaintListSerializer,
    ComplaintDetailSerializer,
    AdminReviewSerializer
)
from .permissions import IsOwner, IsAdmin

class ComplaintCreateAPIView(generics.CreateAPIView):
    serializer_class = ComplaintCreateSerializer
    permission_classes = [IsAuthenticated]


class UserComplaintListAPIView(generics.ListAPIView):
    serializer_class = ComplaintListSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Complaint.objects.filter(user=self.request.user)


class ComplaintDetailAPIView(generics.RetrieveAPIView):
    queryset = Complaint.objects.all()
    serializer_class = ComplaintDetailSerializer
    permission_classes = [IsAuthenticated, IsOwner | IsAdmin]


class AdminComplaintListAPIView(generics.ListAPIView):
    serializer_class = ComplaintListSerializer
    permission_classes = [IsAuthenticated, IsAdmin]

    def get_queryset(self):
        return Complaint.objects.all()


class AdminComplaintReviewAPIView(generics.UpdateAPIView):
    queryset = Complaint.objects.all()
    serializer_class = AdminReviewSerializer
    permission_classes = [IsAuthenticated, IsAdmin]

    def update(self, request, *args, **kwargs):
        complaint = self.get_object()

        status_value = request.data.get('status')

        if status_value not in [
            'Approved',
            'Rejected',
            'In Progress',
            'Resolved'
        ]:
            return Response(
                {"error": "Invalid status"},
                status=status.HTTP_400_BAD_REQUEST
            )

        return super().update(request, *args, **kwargs)
