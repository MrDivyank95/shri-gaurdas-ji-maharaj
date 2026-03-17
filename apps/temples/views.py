from django.shortcuts import render, get_object_or_404

from .models import Temple


def temple_list(request):
    temples = Temple.objects.all()
    return render(request, 'temples/list.html', {'temples': temples})


def temple_detail(request, slug):
    temple = get_object_or_404(Temple, slug=slug)
    return render(request, 'temples/detail.html', {'temple': temple})
