from django.db import models
from django.contrib.auth.models import AbstractUser
# from django.contrib.gis.db import models
# from django.contrib.gis.db.models import GeometryField
from django.core.exceptions import ValidationError
from django.utils.html import mark_safe

# Create your models here.
# User 
class User(AbstractUser):
  first_name = models.CharField(max_length=150, blank=True, null=True)
  last_name = models.CharField(max_length=150, blank=True, null=True)
  phone = models.CharField(max_length=20, unique=True, blank=True, null=True)
  email = models.EmailField(unique=True, blank=True,)

class Continent(models.Model):
    # geom = models.GeometryField(blank=True, null=True)
    continent = models.CharField(max_length=100,)
    continent_code = models.CharField(unique=True, max_length=250)

    def __str__(self):
      return self.continent

class Country(models.Model):
    continent_fk =models.ForeignKey(Continent, on_delete=models.CASCADE, null=True, blank=True)
    # geom = models.GeometryField(blank=True, null=True)
    country = models.CharField(max_length=100, unique=True)
    country_code = models.CharField(unique=True, max_length=250)
    
    class Meta:
        verbose_name_plural = "Countries" 

    def __str__(self):
      return self.country

class Region(models.Model):
    country_fk =models.ForeignKey(Country, on_delete=models.CASCADE, null=True, blank=True)
    # geom = models.GeometryField(blank=True, null=True)
    region = models.CharField(max_length=50,)
    region_code = models.CharField(max_length=250)

    def __str__(self):
      return self.region

class District(models.Model):
    region_fk =models.ForeignKey(Region, on_delete=models.CASCADE, null=True, blank=True)
    district = models.CharField(max_length=50)
    district_code = models.CharField(max_length=254)
    # geom = models.GeometryField(blank=True, null=True)

    def __str__(self):
      return self.district

class Category(models.Model):
    name = models.CharField(max_length=150,)
    code = models.CharField(max_length=150, unique=True)

    def __str__(self):
      return self.name


# Uploaded maps 
class Map(models.Model):
  title = models.CharField(max_length=300)
  description = models.TextField(blank=True, null=True)
  source = models.CharField(max_length=300, blank=True, null=True)
  scale = models.CharField(max_length=50, blank=True, null=True)
  projection = models.CharField(max_length=50, blank=True, null=True)
  resolution = models.CharField(max_length=50, blank=True, null=True)
  image = models.ImageField(upload_to='geoVault/image/')

  categories = models.ManyToManyField(Category, through='MapCategory',related_name='maps')

  # Location Selection
  continent = models.ForeignKey(Continent, on_delete=models.SET_NULL, blank=True, null=True)
  country = models.ForeignKey(Country, on_delete=models.SET_NULL, blank=True, null=True)
  region = models.ForeignKey(Region, on_delete=models.SET_NULL, blank=True, null=True)
  district = models.ForeignKey(District, on_delete=models.SET_NULL, blank=True, null=True)
  created_at = models.DateTimeField(auto_now_add=True)
  updated_at = models.DateTimeField(auto_now=True)
    
  class Meta:
      ordering = ['-created_at']

  # GeoDjango PointField for the map location
#   location = models.PointField(geography=True, blank=True, null=True)

  def clean(self):
    # If a country is selected, set the corresponding continent
    if self.country:
        self.continent = self.country.continent_fk

    # If a region is selected, set the corresponding country and continent
    if self.region:
        self.country = self.region.country_fk
        self.continent = self.region.country_fk.continent_fk

    # If a district is selected, set the corresponding region, country, and continent
    if self.district:
        self.region = self.district.region_fk
        self.country = self.district.region_fk.country_fk
        self.continent = self.district.region_fk.country_fk.continent_fk

    # Validation: Continent should not be empty if country is selected
    if self.country and not self.continent:
        raise ValidationError('Continent cannot be empty if a country is selected.')

    # Validation: Country should not be empty if region is selected
    if self.region and not self.country:
        raise ValidationError('Country cannot be empty if a region is selected.')

    # Validation: Region should not be empty if district is selected
    if self.district and not self.region:
        raise ValidationError('Region cannot be empty if a district is selected.')


  def image_tag(self):
      if self.image:
          return mark_safe(f'<img src="{self.image.url}" style="max-width: 400px; height: auto;" />')
      return "No Image Available"
  
  image_tag.short_description = 'Map Image'

  @staticmethod
  def get_category_count():
      from django.db.models import Count
      return MapCategory.objects.values('category__name').annotate(count=Count('map'))


class MapCategory(models.Model):
    map = models.ForeignKey(Map, on_delete=models.CASCADE)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    
    def __str__(self):
      return f"{self.map.title} - {self.category.name}"