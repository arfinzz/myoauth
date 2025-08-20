from rest_framework import serializers
from account.models import User




class UserLoginSerializer(serializers.ModelSerializer):
  user_id = serializers.CharField(max_length=255)
  class Meta:
    model = User
    fields = ['user_id', 'password']

class UserProfileSerializer(serializers.ModelSerializer):
  class Meta:
    model = User
    fields = ['user_id', 'mail', 'name', 'uniqueiitdid', 'category', 'department']







  