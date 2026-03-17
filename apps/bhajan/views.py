from django.shortcuts import render, get_object_or_404

from .models import Bhajan, BhajanCategory


def bhajan_list(request):
    bhajans = Bhajan.objects.all()
    categories = BhajanCategory.objects.all()

    category_slug = request.GET.get('category')
    active_category = None
    if category_slug:
        active_category = get_object_or_404(BhajanCategory, slug=category_slug)
        bhajans = bhajans.filter(category=active_category)

    context = {
        'bhajans': bhajans,
        'categories': categories,
        'active_category': active_category,
    }
    return render(request, 'bhajan/list.html', context)


def bhajan_detail(request, slug):
    bhajan = get_object_or_404(Bhajan, slug=slug)
    related_bhajans = Bhajan.objects.filter(category=bhajan.category).exclude(pk=bhajan.pk)[:4]

    context = {
        'bhajan': bhajan,
        'related_bhajans': related_bhajans,
    }
    return render(request, 'bhajan/detail.html', context)
