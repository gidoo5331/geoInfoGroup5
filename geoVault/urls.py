"""
URL configuration for geoVault project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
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
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static
from rootApp.autocomplete import *

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('rootApp.urls')),
    path('dashboard', include('dashboard.urls')),

    # Auto complete dropdown
    path('country-autocomplete/', CountryAutocomplete.as_view(), name='country-autocomplete'),
    path('region-autocomplete/', RegionAutocomplete.as_view(), name='region-autocomplete'),
    path('district-autocomplete/', DistrictAutocomplete.as_view(), name='district-autocomplete'),

     
]+ static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)