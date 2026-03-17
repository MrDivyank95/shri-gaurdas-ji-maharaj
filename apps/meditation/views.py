from django.shortcuts import render, get_object_or_404

from .models import MeditationGuide


def meditation_list(request):
    guides = MeditationGuide.objects.filter(is_published=True)
    return render(request, 'meditation/list.html', {'guides': guides})


def meditation_detail(request, slug):
    guide = get_object_or_404(MeditationGuide, slug=slug, is_published=True)
    return render(request, 'meditation/detail.html', {'guide': guide})
