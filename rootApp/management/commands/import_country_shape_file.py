# management/commands/import_countries.py
from django.core.management.base import BaseCommand
from django.contrib.gis.utils import LayerMapping
from rootApp.models import Country, Continent 

class Command(BaseCommand):
    help = 'Import countries from shapefile'

    def add_arguments(self, parser):
        parser.add_argument('shapefile_path', type=str, help='Path to the shapefile')

#    # Get  the continent
#     def handle(self, *args, **options):
#         continent = Continent.objects.get(continent_code='AFR')
#         shapefile_path = options['shapefile_path']
#         mapping = {
#             'country': 'ADM0_NAME',
#             'country_code': 'ISO3',
#             'geom': 'POLYGON',
#             # 'continent_fk': 'fk'
#         }
#         lm = LayerMapping(Country, shapefile_path, mapping, transform=True, encoding='ISO-8859-1')
#         lm.save(strict=True, verbose=True)

#         # Update continent_fk for all imported countries
#         imported_countries = Country.objects.filter(continent_fk__isnull=True)
#         imported_countries.update(continent_fk=continent)
#         self.stdout.write(self.style.SUCCESS(f"Linked {imported_countries.count()} countries to {continent.continent}"))


   # Countries in Europe
    def handle(self, *args, **options):
        continent = Continent.objects.get(continent_code='EUR')
        shapefile_path = options['shapefile_path']
        mapping = {
            'country': 'COUNTRY',
            'country_code': 'GID_0',
            # 'geom': 'POLYGON',
            # 'continent_fk': 'fk'
        }
        lm = LayerMapping(Country, shapefile_path, mapping, transform=True)
        lm.save(strict=True, verbose=True)

        # Update continent_fk for all imported countries
        imported_countries = Country.objects.filter(continent_fk__isnull=True)
        imported_countries.update(continent_fk=continent)
        self.stdout.write(self.style.SUCCESS(f"Linked {imported_countries.count()} countries to {continent.continent}"))

