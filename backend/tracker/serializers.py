from rest_framework import serializers
from .models import MealLog, WorkoutLog, WaterLog, UserProfile

class MealLogSerializer(serializers.ModelSerializer):
    class Meta:
        model  = MealLog
        fields = '__all__'

class WorkoutLogSerializer(serializers.ModelSerializer):
    class Meta:
        model  = WorkoutLog
        fields = '__all__'

class WaterLogSerializer(serializers.ModelSerializer):
    class Meta:
        model  = WaterLog
        fields = '__all__'

class UserProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model  = UserProfile
        fields = '__all__'