from django.urls import path
from . import views

urlpatterns = [
    path('skills/', views.skill_list_view, name='skill_list'),
    path('skills/add/', views.add_skill_view, name='add_skill'),
    path('skills/delete/<int:pk>/', views.delete_skill_view, name='delete_skill'),
]
