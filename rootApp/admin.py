from django.contrib import admin
from .models import Continent, Country, Region, District, Map, User
from django.core.exceptions import ValidationError
from django.forms import ModelForm
from dal import autocomplete
from django import forms


@admin.register(User)

class UserAdmin(admin.ModelAdmin):
    list_display = ['username', 'first_name', 'last_name', 'email']

class ContinentAdmin(admin.ModelAdmin):
    list_display = ('continent', 'continent_code')
    search_fields = ('continent',)

class CountryAdmin(admin.ModelAdmin):
    list_display = ('country', 'continent_fk')
    list_filter = ('continent_fk',)
    search_fields = ('country',)

class RegionAdmin(admin.ModelAdmin):
    list_display = ('region', 'country_fk')
    list_filter = ('country_fk',)
    search_fields = ('region',)

class DistrictAdmin(admin.ModelAdmin):
    list_display = ('district', 'region_fk')
    list_filter = ('region_fk',)
    search_fields = ('district',)

admin.site.register(Continent)
admin.site.register(Country, CountryAdmin)
admin.site.register(Region, RegionAdmin)
admin.site.register(District, DistrictAdmin)


class MapAdminForm(forms.ModelForm):
    class Meta:
        model = Map
        fields = '__all__'
        widgets = {
            'country': autocomplete.ModelSelect2(
                url='country-autocomplete',
                forward=['continent']
            ),
            'region': autocomplete.ModelSelect2(
                url='region-autocomplete',
                forward=['country']
            ),
            'district': autocomplete.ModelSelect2(
                url='district-autocomplete',
                forward=['region']
            ),
        }

class MapAdmin(admin.ModelAdmin):
    form = MapAdminForm
    list_display = ('title', 'continent', 'country', 'region', 'district')
    readonly_fields = ('image_tag',)
admin.site.register(Map, MapAdmin)

