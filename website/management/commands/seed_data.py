from django.core.management.base import BaseCommand
from website.migrations.0002_seed_initial_data import (
    INITIAL_REAL_ESTATE_OFFERINGS,
    INITIAL_SERVICES,
)
from website.models import RealEstateOffering, Service


class Command(BaseCommand):
    help = 'Seed or update default JKG5S services and real estate offerings in the database.'

    def handle(self, *args, **options):
        for item in INITIAL_SERVICES:
            Service.objects.update_or_create(slug=item['slug'], defaults=item)
        for item in INITIAL_REAL_ESTATE_OFFERINGS:
            RealEstateOffering.objects.update_or_create(title=item['title'], defaults=item)
        self.stdout.write(self.style.SUCCESS('Successfully seeded services and real estate offerings.'))
