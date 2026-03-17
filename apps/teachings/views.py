from django.shortcuts import render, get_object_or_404

from .models import Teaching, TeachingCategory


def teaching_list(request):
    teachings = Teaching.objects.all()
    categories = TeachingCategory.objects.all()

    category_slug = request.GET.get('category')
    active_category = None
    if category_slug:
        active_category = get_object_or_404(TeachingCategory, slug=category_slug)
        teachings = teachings.filter(category=active_category)

    context = {
        'teachings': teachings,
        'categories': categories,
        'active_category': active_category,
    }
    return render(request, 'teachings/list.html', context)


def teaching_detail(request, slug):
    teaching = get_object_or_404(Teaching, slug=slug)
    related_teachings = Teaching.objects.filter(category=teaching.category).exclude(pk=teaching.pk)[:4]

    context = {
        'teaching': teaching,
        'related_teachings': related_teachings,
    }
    return render(request, 'teachings/detail.html', context)
