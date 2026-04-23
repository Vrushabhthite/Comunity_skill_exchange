from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import get_user_model
from .models import Feedback
from .forms import FeedbackForm

User = get_user_model()

@login_required
def submit_feedback_view(request, username):
    reviewee = get_object_or_404(User, username=username)
    if reviewee == request.user:
        messages.error(request, "You cannot review yourself.")
        return redirect('profile')
    existing = Feedback.objects.filter(reviewer=request.user, reviewee=reviewee).first()
    if existing:
        messages.warning(request, "You have already submitted feedback for this user.")
        return redirect('user_profile', username=username)
    form = FeedbackForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        fb = form.save(commit=False)
        fb.reviewer = request.user
        fb.reviewee = reviewee
        fb.save()
        messages.success(request, f'Feedback submitted for {reviewee.username}!')
        return redirect('user_profile', username=username)
    return render(request, 'feedback/submit_feedback.html', {'form': form, 'reviewee': reviewee})

@login_required
def all_feedback_view(request, username):
    reviewee = get_object_or_404(User, username=username)
    feedbacks = Feedback.objects.filter(reviewee=reviewee).select_related('reviewer')
    avg_rating = None
    if feedbacks.exists():
        avg_rating = round(sum(f.rating for f in feedbacks) / feedbacks.count(), 1)
    return render(request, 'feedback/all_feedback.html', {
        'reviewee': reviewee, 'feedbacks': feedbacks, 'avg_rating': avg_rating
    })
