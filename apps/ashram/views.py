from django.shortcuts import render, get_object_or_404

from .models import AshramInfo, GuruParampara


def ashram_home(request):
    ashram_info = AshramInfo.objects.first()
    guru_parampara = GuruParampara.objects.all()

    context = {
        'ashram_info': ashram_info,
        'guru_parampara': guru_parampara,
    }
    return render(request, 'ashram/home.html', context)


def guru_detail(request, slug):
    guru = get_object_or_404(GuruParampara, slug=slug)
    return render(request, 'ashram/guru_detail.html', {'guru': guru})
