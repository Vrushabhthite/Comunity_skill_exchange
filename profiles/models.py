from django.db import models
from django.conf import settings

class Profile(models.Model):
    EXPERIENCE_CHOICES = [
        ('beginner', 'Beginner'),
        ('intermediate', 'Intermediate'),
        ('advanced', 'Advanced'),
        ('expert', 'Expert'),
    ]
    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='profile')
    bio = models.TextField(blank=True)
    profile_image = models.ImageField(upload_to='profile_pics/', blank=True, null=True)
    skills_offered = models.TextField(blank=True, help_text='Comma-separated list of skills you can teach')
    skills_wanted = models.TextField(blank=True, help_text='Comma-separated list of skills you want to learn')
    experience_level = models.CharField(max_length=20, choices=EXPERIENCE_CHOICES, default='beginner')
    availability = models.CharField(max_length=200, blank=True, help_text='e.g. Weekends, Evenings')
    location = models.CharField(max_length=100, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.user.username}'s Profile"

    def get_skills_offered_list(self):
        return [s.strip() for s in self.skills_offered.split(',') if s.strip()]

    def get_skills_wanted_list(self):
        return [s.strip() for s in self.skills_wanted.split(',') if s.strip()]
