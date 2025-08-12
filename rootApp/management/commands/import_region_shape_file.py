# management/commands/import_regions.py
from django.core.management.base import BaseCommand
from django.contrib.gis.utils import LayerMapping
from rootApp.models import Country, Continent, Region 

class Command(BaseCommand):
    help = 'Import regions from shapefile'

    def add_arguments(self, parser):
        parser.add_argument('shapefile_path', type=str, help='Path to the shapefile')

#    # Get  the Country
#     def handle(self, *args, **options):
#         country = Country.objects.get(country='Ghana')
#         shapefile_path = options['shapefile_path']
#         mapping = {
#             'region': 'REGION',
#             'reg_code': 'REG_CODE',
#             'geom': 'POLYGON',
#         }
#         lm = LayerMapping(Region, shapefile_path, mapping, transform=True, encoding='ISO-8859-1')
#         lm.save(strict=True, verbose=True)

#         # Update country_fk for all imported regions
#         imported_regions = Region.objects.filter(country_fk__isnull=True)
#         imported_regions.update(country_fk=country)
#         self.stdout.write(self.style.SUCCESS(f"Linked {imported_regions.count()} regions to {country.country}"))


   # Nigeria Regional Boundaries
    def handle(self, *args, **options):
        country = Country.objects.get(country_code='NGA')
        shapefile_path = options['shapefile_path']
        mapping = {
            'region': 'admin2Name',
            'reg_code': 'admin2Pcod',
            # 'geom': 'POLYGON',
        }
        lm = LayerMapping(Region, shapefile_path, mapping, transform=True, encoding='ISO-8859-1')
        lm.save(strict=True, verbose=True)

        # Update country_fk for all imported regions
        imported_regions = Region.objects.filter(country_fk__isnull=True)
        imported_regions.update(country_fk=country)
        self.stdout.write(self.style.SUCCESS(f"Linked {imported_regions.count()} regions to {country.country}"))
