from rest_framework import serializers
from django.contrib.auth.models import User
import re



class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'email']
import re
from rest_framework import serializers
from django.contrib.auth.models import User

class RegisterSerializer(serializers.ModelSerializer):
    ConfirmPassword = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password', 'ConfirmPassword']
        extra_kwargs = { 'password': {'write_only': True} }

    def validate(self, data):
        if len(data['password']) < 8:
            raise serializers.ValidationError("Password must be at least 8 characters long")

        if not re.search(r'[A-Z]', data['password']):
            raise serializers.ValidationError("Password must contain at least one uppercase letter")

        if not re.search(r'[0-9]', data['password']):
            raise serializers.ValidationError("Password must contain at least one digit")

        if data['password'] != data['ConfirmPassword']:
            raise serializers.ValidationError("Passwords do not match")

        if User.objects.filter(username=data['username']).exists():
            raise serializers.ValidationError("Username already exists")

        if User.objects.filter(email=data['email']).exists():
            raise serializers.ValidationError("Email already exists")

        return data

    def create(self, validated_data):
        validated_data.pop("ConfirmPassword")
        return User.objects.create_user(
            username=validated_data["username"],
            email=validated_data["email"],
            password=validated_data["password"]
        )

class LoginSerializer(serializers.Serializer):
    email = serializers.EmailField()
    password = serializers.CharField(write_only=True)

    def validate(self, data):
        email = data.get("email")
        password = data.get("password")
        user = User.objects.filter(email=email).first()

        if user and user.check_password(password):
            data["user"] = user
            return data

            raise serializers.ValidationError("Invalid email or password")