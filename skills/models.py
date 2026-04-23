from django.db import models
from django.conf import settings

CATEGORY_CHOICES = [
    ('technology', 'Technology'),
    ('arts', 'Arts & Crafts'),
    ('music', 'Music'),
    ('language', 'Language'),
    ('cooking', 'Cooking'),
    ('fitness', 'Fitness & Sports'),
    ('business', 'Business'),
    ('academic', 'Academic'),
    ('other', 'Other'),
]

class Skill(models.Model):
    skill_name = models.CharField(max_length=100)
    description = models.TextField()
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES, default='other')
    user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='skills')
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.skill_name} by {self.user.username}"
