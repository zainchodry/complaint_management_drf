from rest_framework import serializers
from django.contrib.auth import get_user_model, password_validation

User = get_user_model()

class RegisterSerializer(serializers.ModelSerializer):
    Role_Choices = [
        ('admin', 'Admin'),
        ('user', 'User'),
        ('staff', 'Staff')
    ]
    password = serializers.CharField(write_only=True, required=True, validators=[password_validation.validate_password])
    confirm_password = serializers.CharField(write_only=True, required=True)
    role = serializers.ChoiceField(choices=Role_Choices, required=True)

    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email', 'password', 'confirm_password', 'role']

    def validate(self, attrs):
        email = attrs.get('email')
        password = attrs.get('password')
        confirm_password = attrs.get('confirm_password')
        first_name = attrs.get('first_name')
        last_name = attrs.get('last_name')

        if User.objects.filter(email=email).exists():
            raise serializers.ValidationError({"email": "Email is already in use."})
        
        if password != confirm_password:
            raise serializers.ValidationError({"password": "Password and Confirm Password do not match."})
        
        if not first_name[0].isupper():
            raise serializers.ValidationError({"first_name": "First name must start with an uppercase letter."})
        
        if not last_name[0].isupper():
            raise serializers.ValidationError({"last_name": "Last name must start with an uppercase letter."})
        
        return attrs
    
    def create(self, validated_data):
        validated_data.pop('confirm_password')
        password = validated_data.pop('password')

        user = User.objects.create_user(**validated_data, password=password)
        user.save()
        return user
    
class PasswordChangeSerializer(serializers.Serializer):
    old_password = serializers.CharField(required=True)
    new_password = serializers.CharField(required=True)
    confirm_password = serializers.CharField(required=True)

    def validate(self, attrs):
        user = self.context['request'].user
        old_password = attrs.get('old_password')
        new_password = attrs.get('new_password')
        confirm_password = attrs.get('confirm_password')

        if not user.check_password(old_password):
            raise serializers.ValidationError(
                {"old_password": "Old password is incorrect."}
            )

        if new_password != confirm_password:
            raise serializers.ValidationError(
                {"confirm_password": "Passwords do not match."}
            )

        password_validation.validate_password(new_password, user)
        return attrs

    def save(self, **kwargs):
        user = self.context['request'].user
        user.set_password(self.validated_data['new_password'])
        user.save()
        return user
    
class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'first_name', 'last_name', 'email', 'role', 'is_active', 'date_joined']

