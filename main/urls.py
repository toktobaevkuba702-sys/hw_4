from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from users.views import (
    register_view,
    auth_login_view,
    auth_logout_view,
    profile_view,
)

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', include('book.urls')),
    path('', include('cloth.urls')),

    path('register/', register_view, name='register'),
    path('login/', auth_login_view, name='login'),
    path('logout/', auth_logout_view, name='logout'),
    path('profile/', profile_view, name='profile'),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)