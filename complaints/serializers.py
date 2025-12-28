from rest_framework import serializers
from .models import Complaint
from accounts.models import User

class ComplaintCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Complaint
        fields = ('id', 'title', 'description')

    def create(self, validated_data):
        user = self.context['request'].user
        return Complaint.objects.create(user=user, **validated_data)


class ComplaintListSerializer(serializers.ModelSerializer):
    user_email = serializers.CharField(source='user.email', read_only=True)

    class Meta:
        model = Complaint
        fields = (
            'id',
            'title',
            'status',
            'user_email',
            'created_at'
        )


class ComplaintDetailSerializer(serializers.ModelSerializer):
    user_email = serializers.CharField(source='user.email', read_only=True)
    assigned_to_email = serializers.CharField(
        source='assigned_to.email',
        read_only=True
    )

    class Meta:
        model = Complaint
        fields = '__all__'


class AdminReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Complaint
        fields = ('status', 'admin_review', 'assigned_to')
