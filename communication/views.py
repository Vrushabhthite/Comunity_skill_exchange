from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.contrib.auth import get_user_model
from django.db.models import Q
from .models import Message
from .forms import MessageForm

User = get_user_model()

@login_required
def inbox_view(request):
    # Get unique conversation partners
    partners_sent = Message.objects.filter(sender=request.user).values_list('receiver', flat=True)
    partners_recv = Message.objects.filter(receiver=request.user).values_list('sender', flat=True)
    partner_ids = set(list(partners_sent) + list(partners_recv))
    partners = User.objects.filter(id__in=partner_ids)
    unread_count = Message.objects.filter(receiver=request.user, is_read=False).count()
    return render(request, 'communication/inbox.html', {
        'partners': partners,
        'unread_count': unread_count
    })

@login_required
def conversation_view(request, username):
    other_user = get_object_or_404(User, username=username)
    if other_user == request.user:
        return redirect('inbox')
    chat = Message.objects.filter(
        Q(sender=request.user, receiver=other_user) |
        Q(sender=other_user, receiver=request.user)
    ).order_by('timestamp')
    # Mark as read
    chat.filter(receiver=request.user, is_read=False).update(is_read=True)
    form = MessageForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        msg = form.save(commit=False)
        msg.sender = request.user
        msg.receiver = other_user
        msg.save()
        return redirect('conversation', username=username)
    return render(request, 'communication/conversation.html', {
        'other_user': other_user,
        'chat': chat,
        'form': form,
    })
