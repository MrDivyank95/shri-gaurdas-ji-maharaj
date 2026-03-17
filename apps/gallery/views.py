from django.shortcuts import render, get_object_or_404

from .models import GalleryCategory, Photo, Video


def gallery_home(request):
    categories = GalleryCategory.objects.all()

    category_slug = request.GET.get('category')
    active_category = None

    photos = Photo.objects.all()
    videos = Video.objects.all()

    if category_slug:
        active_category = get_object_or_404(GalleryCategory, slug=category_slug)
        photos = photos.filter(category=active_category)
        videos = videos.filter(category=active_category)

    context = {
        'categories': categories,
        'active_category': active_category,
        'photos': photos,
        'videos': videos,
    }
    return render(request, 'gallery/home.html', context)
