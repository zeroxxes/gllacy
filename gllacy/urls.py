"""
URL configuration for gllacy project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from home.views import home
from catalog.views import catalog
from django.conf import settings
from django.conf.urls.static import static
from forms.views import newsletter, ty, helpletter, search
from users.views import register, editprofile
from django.contrib.auth import views as auth_views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', home, name='home_url'),
    path('catalog/', catalog, name='catalog_url'),
    path('newsletter/', newsletter, name='newsletter_url'),
    path('ty/', ty, name='ty_url'),
    path('help/', helpletter, name='help_url'),
    path('search/', search, name='search_url'),
    path('register/', register, name='register_url'),
    path('login/', auth_views.LoginView.as_view(), name='login_url'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout_url'),
    path('edit_profile/', editprofile, name='edit_profile_url'),

    path('password_reset/', auth_views.PasswordResetView.as_view(), name='password_reset'),
    path('password_reset/done/', auth_views.PasswordResetDoneView.as_view(), name='password_reset_done'),
    path('reset/<uidb64>/<token>/', auth_views.PasswordResetConfirmView.as_view(), name='password_reset_confirm'),
    path('reset/done/', auth_views.PasswordResetCompleteView.as_view(), name='password_reset_complete')
]

# uidb64 — это закодированный идентификатор пользователя. Он используется для безопасной передачи ID пользователя через URL.
# token — это временный и уникальный ключ, который используется для проверки действительности запроса на сброс пароля.
# Django автоматически генерирует эти значения, обеспечивая безопасность.

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)