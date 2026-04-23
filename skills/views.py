from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.db.models import Q
from .models import Skill, CATEGORY_CHOICES
from .forms import SkillForm

def skill_list_view(request):
    query = request.GET.get('q', '')
    category = request.GET.get('category', '')
    skills = Skill.objects.select_related('user').all()
    if query:
        skills = skills.filter(Q(skill_name__icontains=query) | Q(description__icontains=query))
    if category:
        skills = skills.filter(category=category)
    return render(request, 'skills/skill_list.html', {
        'skills': skills,
        'query': query,
        'category': category,
        'categories': CATEGORY_CHOICES,
    })

@login_required
def add_skill_view(request):
    form = SkillForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        skill = form.save(commit=False)
        skill.user = request.user
        skill.save()
        messages.success(request, f'Skill "{skill.skill_name}" added successfully!')
        return redirect('skill_list')
    return render(request, 'skills/add_skill.html', {'form': form})

@login_required
def delete_skill_view(request, pk):
    skill = get_object_or_404(Skill, pk=pk, user=request.user)
    if request.method == 'POST':
        skill.delete()
        messages.success(request, 'Skill deleted.')
    return redirect('skill_list')
