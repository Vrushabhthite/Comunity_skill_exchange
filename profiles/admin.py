from django.contrib import admin
from .models import Profile

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ['user', 'experience_level', 'location', 'updated_at']
    search_fields = ['user__username', 'skills_offered', 'skills_wanted']
