from django.shortcuts import render, redirect
from django.contrib import messages
from django.db.models import Q
from django.utils import timezone

from .models import SiteSettings, ContactMessage
from apps.teachings.models import Teaching
from apps.events.models import Event
from apps.blog.models import BlogPost
from apps.temples.models import Temple
from apps.bhajan.models import Bhajan
from apps.books.models import Book
from apps.meditation.models import MeditationGuide


def home(request):
    featured_teachings = Teaching.objects.filter(is_featured=True)[:6]
    upcoming_events = Event.objects.filter(date__gte=timezone.now().date())[:6]
    featured_posts = BlogPost.objects.filter(is_published=True, is_featured=True)[:3]
    live_event = Event.objects.filter(is_live=True).first()
    site_settings = SiteSettings.objects.first()

    context = {
        'featured_teachings': featured_teachings,
        'upcoming_events': upcoming_events,
        'featured_posts': featured_posts,
        'live_event': live_event,
        'site_settings': site_settings,
    }
    return render(request, 'core/home.html', context)


def about(request):
    site_settings = SiteSettings.objects.first()
    return render(request, 'core/about.html', {'site_settings': site_settings})


def contact(request):
    if request.method == 'POST':
        ContactMessage.objects.create(
            name=request.POST.get('name', ''),
            email=request.POST.get('email', ''),
            phone=request.POST.get('phone', ''),
            subject=request.POST.get('subject', ''),
            message=request.POST.get('message', ''),
        )
        messages.success(request, 'Your message has been sent successfully. We will get back to you soon.')
        return redirect('core:contact')

    return render(request, 'core/contact.html')


def search(request):
    query = request.GET.get('q', '').strip()
    results = {
        'teachings': [],
        'events': [],
        'blog_posts': [],
        'temples': [],
        'bhajans': [],
        'books': [],
        'meditation_guides': [],
    }

    if query:
        results['teachings'] = Teaching.objects.filter(
            Q(title__icontains=query) | Q(description__icontains=query)
        )
        results['events'] = Event.objects.filter(
            Q(title__icontains=query) | Q(description__icontains=query)
        )
        results['blog_posts'] = BlogPost.objects.filter(
            Q(title__icontains=query) | Q(content__icontains=query),
            is_published=True,
        )
        results['temples'] = Temple.objects.filter(
            Q(name__icontains=query) | Q(description__icontains=query)
        )
        results['bhajans'] = Bhajan.objects.filter(
            Q(title__icontains=query) | Q(lyrics__icontains=query)
        )
        results['books'] = Book.objects.filter(
            Q(title__icontains=query) | Q(description__icontains=query)
        )
        results['meditation_guides'] = MeditationGuide.objects.filter(
            Q(title__icontains=query) | Q(description__icontains=query),
            is_published=True,
        )

    total_results = sum(qs.count() if hasattr(qs, 'count') else len(qs) for qs in results.values())

    context = {
        'query': query,
        'results': results,
        'total_results': total_results,
    }
    return render(request, 'search/results.html', context)
