import os
import joblib
import numpy as np
from pathlib import Path
from django.conf import settings
from rest_framework import generics, status
from rest_framework.decorators import api_view
from rest_framework.response import Response
from .models import MealLog, WorkoutLog, WaterLog
from .serializers import (MealLogSerializer, WorkoutLogSerializer,
                           WaterLogSerializer)

# ── Load your ML model once at startup ──────────────────────────────
MODELS_DIR = settings.ML_MODELS_DIR

try:
    MODEL  = joblib.load(MODELS_DIR / 'calorie_model.pkl')
    SCALER = joblib.load(MODELS_DIR / 'scaler.pkl')
    LABEL_ENCODER = joblib.load(MODELS_DIR / 'label_encoder.pkl')
    print("✅ ML model loaded successfully")
except Exception as e:
    MODEL = None
    print(f"⚠️  ML model not loaded: {e}")


# ── ML Prediction endpoint ───────────────────────────────────────────
@api_view(['POST'])
def predict_calories(request):
    food_name     = request.data.get('food', '').strip()
    portion_grams = float(request.data.get('portion_g', 100))

    if not food_name:
        return Response({'error': 'food field is required'}, status=400)

    if MODEL is None:
        return Response({'error': 'ML model not loaded'}, status=500)

    try:
        # ── Adapt these lines to match YOUR model's input features ──
        food_encoded = LABEL_ENCODER.transform([food_name])[0]
        features     = np.array([[food_encoded, portion_grams]])
        features_sc  = SCALER.transform(features)
        predicted    = float(MODEL.predict(features_sc)[0])
        # ────────────────────────────────────────────────────────────

        return Response({
            'food':      food_name,
            'portion_g': portion_grams,
            'calories':  round(predicted, 1),
        })

    except Exception as e:
        return Response({'error': str(e)}, status=500)


# ── Meal Log CRUD ─────────────────────────────────────────────────────
class MealLogView(generics.ListCreateAPIView):
    serializer_class = MealLogSerializer

    def get_queryset(self):
        # Return today's meals by default
        from django.utils import timezone
        date = self.request.query_params.get('date', timezone.now().date())
        return MealLog.objects.filter(date=date).order_by('-created_at')


class MealDetailView(generics.DestroyAPIView):
    queryset         = MealLog.objects.all()
    serializer_class = MealLogSerializer


# ── Workout Log CRUD ──────────────────────────────────────────────────
class WorkoutLogView(generics.ListCreateAPIView):
    serializer_class = WorkoutLogSerializer

    def get_queryset(self):
        from django.utils import timezone
        date = self.request.query_params.get('date', timezone.now().date())
        return WorkoutLog.objects.filter(date=date).order_by('-created_at')


# ── Water Log ─────────────────────────────────────────────────────────
@api_view(['GET', 'POST'])
def water_log(request):
    from django.utils import timezone
    today = timezone.now().date()
    log, _ = WaterLog.objects.get_or_create(date=today)

    if request.method == 'POST':
        action = request.data.get('action', 'add')
        if action == 'add':
            log.glasses = min(log.glasses + 1, 12)
        elif action == 'reset':
            log.glasses = 0
        log.save()

    return Response({'date': str(log.date), 'glasses': log.glasses})


# ── Weekly Stats (for Progress Chart) ────────────────────────────────
@api_view(['GET'])
def weekly_stats(request):
    from django.utils import timezone
    from datetime import timedelta

    today = timezone.now().date()
    stats = []

    for i in range(6, -1, -1):                    # last 7 days
        day = today - timedelta(days=i)
        meals    = MealLog.objects.filter(date=day)
        workouts = WorkoutLog.objects.filter(date=day)

        stats.append({
            'day':      day.strftime('%a'),
            'date':     str(day),
            'calories': sum(m.calories for m in meals),
            'burned':   sum(w.calories_burned for w in workouts),
            'workoutMins': sum(w.duration_min for w in workouts),
        })

    return Response(stats)