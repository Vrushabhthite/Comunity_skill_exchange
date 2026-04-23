from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from skills.models import Skill
from .models import SkillRequest
from .forms import SkillRequestForm

@login_required
def send_request_view(request, skill_id):
    skill = get_object_or_404(Skill, pk=skill_id)
    if skill.user == request.user:
        messages.error(request, "You cannot send a request for your own skill.")
        return redirect('skill_list')
    existing = SkillRequest.objects.filter(sender=request.user, skill=skill).first()
    if existing:
        messages.warning(request, "You have already sent a request for this skill.")
        return redirect('my_requests')
    form = SkillRequestForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        req = form.save(commit=False)
        req.sender = request.user
        req.receiver = skill.user
        req.skill = skill
        req.save()
        messages.success(request, f'Request sent to {skill.user.username}!')
        return redirect('my_requests')
    return render(request, 'matching/send_request.html', {'form': form, 'skill': skill})

@login_required
def my_requests_view(request):
    sent = SkillRequest.objects.filter(sender=request.user).select_related('receiver', 'skill')
    received = SkillRequest.objects.filter(receiver=request.user).select_related('sender', 'skill')
    return render(request, 'matching/my_requests.html', {'sent': sent, 'received': received})

@login_required
def update_request_view(request, pk, action):
    req = get_object_or_404(SkillRequest, pk=pk, receiver=request.user)
    if action == 'accept':
        req.status = 'accepted'
        messages.success(request, f'Request from {req.sender.username} accepted!')
    elif action == 'reject':
        req.status = 'rejected'
        messages.info(request, f'Request from {req.sender.username} rejected.')
    elif action == 'complete':
        req.status = 'completed'
        messages.success(request, 'Session marked as completed!')
    req.save()
    return redirect('my_requests')
