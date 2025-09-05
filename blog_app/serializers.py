from rest_framework import serializers
from .models import BlogModel

class BlogSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField(read_only=True)
    class Meta:

        model = BlogModel
        fields = '__all__'
        read_only_fields = ['user', 'created_at']