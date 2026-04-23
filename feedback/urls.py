from django.urls import path
from . import views

urlpatterns = [
    path('feedback/<str:username>/', views.submit_feedback_view, name='submit_feedback'),
    path('feedback/<str:username>/all/', views.all_feedback_view, name='all_feedback'),
]
