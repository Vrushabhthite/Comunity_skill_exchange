from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import get_user_model
from .models import Profile
from .forms import ProfileForm
from feedback.models import Feedback

User = get_user_model()

@login_required
def profile_view(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    feedbacks = Feedback.objects.filter(reviewee=request.user).select_related('reviewer')
    avg_rating = None
    if feedbacks.exists():
        avg_rating = round(sum(f.rating for f in feedbacks) / feedbacks.count(), 1)
    return render(request, 'profiles/profile.html', {
        'profile': profile,
        'feedbacks': feedbacks,
        'avg_rating': avg_rating,
    })

@login_required
def edit_profile_view(request):
    profile, created = Profile.objects.get_or_create(user=request.user)
    form = ProfileForm(request.POST or None, request.FILES or None, instance=profile)
    if request.method == 'POST' and form.is_valid():
        form.save()
        messages.success(request, 'Profile updated successfully!')
        return redirect('profile')
    return render(request, 'profiles/edit_profile.html', {'form': form})

def user_profile_view(request, username):
    user = get_object_or_404(User, username=username)
    profile, _ = Profile.objects.get_or_create(user=user)
    feedbacks = Feedback.objects.filter(reviewee=user).select_related('reviewer')
    avg_rating = None
    if feedbacks.exists():
        avg_rating = round(sum(f.rating for f in feedbacks) / feedbacks.count(), 1)
    return render(request, 'profiles/user_profile.html', {
        'viewed_user': user,
        'profile': profile,
        'feedbacks': feedbacks,
        'avg_rating': avg_rating,
    })
