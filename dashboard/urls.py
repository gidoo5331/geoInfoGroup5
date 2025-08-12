from django.urls import path
from .views import *

app_name = 'dashboard'

urlpatterns = [
  path('', dashboardView, name = 'dashboard'),
  path('/users', usersView, name = 'dashboard_users'),

  # Locations
  path('/continents', continentsView, name = 'dashboard_continents'),
  path('/countries', countriesView, name = 'dashboard_countries'),
  path('/regions', regionsView, name = 'dashboard_regions'),
  path('/districts', districtsView, name = 'dashboard_districts'),

  path('/get-countries', getCountries),
  path('/get-regions', getRegions),
  path('/get-districts', getDistricts),
  path('/get-region-chain', getRegionChain, name='get_region_chain'),
  path('/get-country-chain', getCountryChain, name='get_country_chain'),
  path('/get-map-categories', getMapCategories, name='get_map_categories'),

  path('/maps', mapsView, name = 'maps'),
  path('/add-map', addMapView, name = 'add_map'),
  path('/map/edit', editMap, name='edit_map'),
  path('/categories', categoriesView, name = 'categories_url'),
  path('/key-words', keyWordsView, name = 'key_words'),
]