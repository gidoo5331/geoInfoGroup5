from django.urls import path
from .views import *

app_name = 'root_app'

urlpatterns = [
  path('', indexView, name = 'home'),
  path('login', loginView, name = 'login'),
  path('logout', logoutView, name='logout'),  

  path('about', about, name='about'),
  path('contact', contact, name='contact'),
  path('maps', maps, name='maps'),
]