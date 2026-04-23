from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator

class Feedback(models.Model):
    reviewer = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='given_feedback')
    reviewee = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='received_feedback')
    rating = models.IntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        unique_together = ['reviewer', 'reviewee']

    def __str__(self):
        return f"{self.reviewer} → {self.reviewee} | {self.rating}★"

    def get_star_range(self):
        return range(self.rating)
