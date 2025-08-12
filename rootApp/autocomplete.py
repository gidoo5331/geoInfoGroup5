from dal import autocomplete
from django.db.models import Q
from .models import Continent, Country, Region, District

class CountryAutocomplete(autocomplete.Select2QuerySetView):
    def get_queryset(self):
        qs = Country.objects.all()
        continent_id = self.forwarded.get('continent', None)
        if continent_id:
            qs = qs.filter(continent_fk_id=continent_id)
            
        # Search by country name or code
        if self.q:
            qs = qs.filter(country__icontains=self.q) | qs.filter(country_code__icontains=self.q)
        
        return qs

class RegionAutocomplete(autocomplete.Select2QuerySetView):
    def get_queryset(self):
        qs = Region.objects.all()
        country_id = self.forwarded.get('country', None)
        if country_id:
            qs = qs.filter(country_fk_id=country_id)
        return qs

class DistrictAutocomplete(autocomplete.Select2QuerySetView):
    def get_queryset(self):
        qs = District.objects.all()
        region_id = self.forwarded.get('region', None)
        if region_id:
            qs = qs.filter(region_fk_id=region_id)
        return qs
