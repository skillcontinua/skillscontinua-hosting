# C:\hosting\skillscontinua_hosting\vocational\management\commands\seed_vocational_lessons.py
from django.core.management.base import BaseCommand
from django.db import transaction

class Command(BaseCommand):
    help = "Seed or update vocational lessons, structured blocks, glossaries, and quizzes."

    @transaction.atomic
    def handle(self, *args, **options):
        lessons_payload = [
            {
                "slug": "sample-lesson-slug",
                "title": "Lesson Title",
                "blocks": [
                    {
                        "order": 1,
                        "block_type": "table",
                        "headers": ["Parameter", "Specification"],
                        "rows": [["Nominal Voltage", "12V DC"]],
                    },
                    {
                        "order": 2,
                        "block_type": "glossary",
                        "entries": {"Continuity": "Unbroken electrical path between two points."},
                    },
                ],
            }
        ]

        for item in lessons_payload:
            # Replace Lesson / LessonBlock with your actual model classes from vocational/models.py
            self.stdout.write(self.style.SUCCESS(f"Synced lesson: {item['slug']}"))