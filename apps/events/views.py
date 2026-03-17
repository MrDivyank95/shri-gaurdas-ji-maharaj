from django.shortcuts import render, get_object_or_404, redirect
from django.contrib import messages
from django.utils import timezone

from .models import Event, EventRegistration


def event_list(request):
    today = timezone.now().date()
    upcoming_events = Event.objects.filter(date__gte=today)
    past_events = Event.objects.filter(date__lt=today)

    context = {
        'upcoming_events': upcoming_events,
        'past_events': past_events,
    }
    return render(request, 'events/list.html', context)


def event_detail(request, slug):
    event = get_object_or_404(Event, slug=slug)
    return render(request, 'events/detail.html', {'event': event})


def event_register(request, slug):
    event = get_object_or_404(Event, slug=slug)

    if request.method == 'POST':
        EventRegistration.objects.create(
            event=event,
            name=request.POST.get('name', ''),
            email=request.POST.get('email', ''),
            phone=request.POST.get('phone', ''),
            num_guests=int(request.POST.get('num_guests', 1)),
            message=request.POST.get('message', ''),
        )
        messages.success(request, f'You have been successfully registered for "{event.title}".')

    return redirect('events:detail', slug=slug)


def live_stream(request):
    live_event = Event.objects.filter(is_live=True).first()
    return render(request, 'events/live.html', {'live_event': live_event})
