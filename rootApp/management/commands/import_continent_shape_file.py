# management/commands/import_continents.py
from django.core.management.base import BaseCommand
# from django.contrib.gis.utils import LayerMapping
from rootApp.models import Continent

class Command(BaseCommand):
    help = 'Import continents from shapefile'

    def add_arguments(self, parser):
        parser.add_argument('shapefile_path', type=str, help='Path to the shapefile')

    def handle(self, *args, **options):
        shapefile_path = options['shapefile_path']
        mapping = {
            'continent': 'CONTINENT',
            'continent_code': 'CONT_CODE',
            # 'geom': 'POLYGON',
        }
        # lm = LayerMapping(Continent, shapefile_path, mapping, transform=True)
        # lm.save(strict=True, verbose=True)
