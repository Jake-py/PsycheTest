import os

from django.core.management.base import BaseCommand
from dotenv import load_dotenv

from psychetapp.models import CustomUser


class Command(BaseCommand):
    help = 'Creates or updates initial admin and psychologist accounts from .env.'

    def handle(self, *args, **options):
        load_dotenv()

        accounts = [
            {
                'username': os.getenv('ADMIN_USERNAME'),
                'password': os.getenv('ADMIN_PASSWORD'),
                'role': 'superadmin',
                'is_staff': True,
                'is_superuser': True,
            },
            {
                'username': os.getenv('PSYCH_USERNAME'),
                'password': os.getenv('PSYCH_PASSWORD'),
                'role': 'psychologist',
                'is_staff': False,
                'is_superuser': False,
            },
        ]

        for account in accounts:
            username = account['username']
            password = account['password']

            if not username or not password:
                self.stdout.write(self.style.WARNING(f"Skipped account with missing credentials for role {account['role']}."))
                continue

            user, created = CustomUser.objects.get_or_create(
                username=username,
                defaults={
                    'role': account['role'],
                    'is_staff': account['is_staff'],
                    'is_superuser': account['is_superuser'],
                },
            )

            user.role = account['role']
            user.is_staff = account['is_staff']
            user.is_superuser = account['is_superuser']
            user.set_password(password)
            user.save()

            action = 'Created' if created else 'Updated'
            self.stdout.write(self.style.SUCCESS(f"{action} {account['role']} account: {username}"))
