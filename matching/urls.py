from django.urls import path
from . import views

urlpatterns = [
    path('match/request/<int:skill_id>/', views.send_request_view, name='send_request'),
    path('match/requests/', views.my_requests_view, name='my_requests'),
    path('match/request/<int:pk>/<str:action>/', views.update_request_view, name='update_request'),
]
