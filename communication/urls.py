from django.urls import path
from . import views

urlpatterns = [
    path('messages/', views.inbox_view, name='inbox'),
    path('messages/<str:username>/', views.conversation_view, name='conversation'),
]
