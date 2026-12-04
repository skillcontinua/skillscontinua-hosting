from django.core.management import call_command
from django.core.management.base import BaseCommand


class Command(BaseCommand):
    help = "Syncs cybergogy 7-language fields cleanly without rate-limit hangs."

    def add_arguments(self, parser):
        parser.add_argument("--live", action="store_true", help="Attempt live API translation if not rate-limited")

    def handle(self, *args, **options):
        call_command("sync_framework_translations", app="cybergogy", live=options["live"])
