from django.urls import path
from .views import contact_view, home_view, success_view, success2_view,login_view

from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('', home_view, name='home'),         # Home page
    path('contact/', contact_view, name='contact'),  # Contact page
    path('success/', success_view, name='success'),  # Success page
    path('success2/', success2_view, name='success2'), # Success2 page
    path('login/', login_view, name='login'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
