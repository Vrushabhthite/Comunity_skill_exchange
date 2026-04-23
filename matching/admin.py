from django.contrib import admin
from .models import SkillRequest

@admin.register(SkillRequest)
class SkillRequestAdmin(admin.ModelAdmin):
    list_display = ['sender', 'receiver', 'skill', 'status', 'created_at']
    list_filter = ['status']
    search_fields = ['sender__username', 'receiver__username', 'skill__skill_name']
