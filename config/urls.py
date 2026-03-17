from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

admin.site.site_header = 'Shri Gaurdas Ji Maharaj'
admin.site.site_title = 'Shri Gaurdas Ji Maharaj'
admin.site.index_title = 'Site Administration'

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('apps.core.urls')),
    path('teachings/', include('apps.teachings.urls')),
    path('events/', include('apps.events.urls')),
    path('bhajan/', include('apps.bhajan.urls')),
    path('ashram/', include('apps.ashram.urls')),
    path('gallery/', include('apps.gallery.urls')),
    path('temples/', include('apps.temples.urls')),
    path('blog/', include('apps.blog.urls')),
    path('donate/', include('apps.donate.urls')),
    path('meditation/', include('apps.meditation.urls')),
    path('books/', include('apps.books.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
