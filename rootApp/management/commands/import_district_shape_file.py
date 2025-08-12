# management/commands/import_districts.py
from django.core.management.base import BaseCommand
from django.contrib.gis.utils import LayerMapping
from rootApp.models import Country, Continent, Region, District
import fiona


class Command(BaseCommand):
    help = 'Import districts from shapefile and link them to regions'

    def add_arguments(self, parser):
        parser.add_argument('shapefile_path', type=str, help='Path to the shapefile')

   # Get  the Region
    def handle(self, *args, **options):
        shapefile_path = options['shapefile_path']
        mapping = {
            'district': 'DISTRICT',
            'district_code': 'DISTRICT',
            # 'geom': 'POLYGON',
        }
        lm = LayerMapping(District, shapefile_path, mapping, transform=True, encoding='ISO-8859-1')
        lm.save(strict=True, verbose=True)

        # Open the shapefile and extract region names
        with fiona.open(shapefile_path) as shapefile:
            linked_count = 0
            not_found = []

            for feature in shapefile:
                # Get the district name and region name from the shapefile
                district_name = feature['properties']['DISTRICT']
                region_name = feature['properties']['REGION']  # Change 'REGION' to the actual column name

                # Store region name in a variable
                region_variable = region_name
                self.stdout.write(self.style.SUCCESS(f"Extracted region: {region_variable}"))

                # Link district to region
                try:
                    # Find the district object by name
                    district = District.objects.get(district=district_name, region_fk__isnull=True)

                    # Find the corresponding Region object
                    region = Region.objects.get(region='region_variable')
                    district.region_fk = region
                    district.save()
                    linked_count += 1
                except District.DoesNotExist:
                    self.stdout.write(self.style.WARNING(f"District '{district_name}' not found in the database."))
                except Region.DoesNotExist:
                    not_found.append(region_variable)
                    self.stdout.write(self.style.WARNING(f"Region '{region_variable}' not found for district '{district_name}'"))
                except Region.MultipleObjectsReturned:
                    self.stdout.write(self.style.WARNING(f"Multiple regions found for '{region_variable}', please check your data."))

        # Display summary
        self.stdout.write(self.style.SUCCESS(f"Linked {linked_count} districts to their respective regions."))
        if not_found:
            self.stdout.write(self.style.WARNING(f"Regions not found: {', '.join(not_found)}"))
