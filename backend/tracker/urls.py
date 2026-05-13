from django.urls import path
from . import views

urlpatterns = [
    # ML prediction — your model
    path('predict-calories/', views.predict_calories),

    # Meal log
    path('meals/',        views.MealLogView.as_view()),
    path('meals/<int:pk>/', views.MealDetailView.as_view()),

    # Workout log
    path('workouts/',     views.WorkoutLogView.as_view()),

    # Water log
    path('water/',        views.water_log),

    # Progress chart data
    path('stats/weekly/', views.weekly_stats),
]