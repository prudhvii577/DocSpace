from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from documents.models import Document, DocumentShare


class Command(BaseCommand):
    help = 'Create three public demo accounts and one sample shared document. Existing documents are not overwritten.'

    def handle(self, *args, **options):
        users = {}
        for name in ('alex', 'sarah', 'john'):
            user, created = get_user_model().objects.get_or_create(username=name, defaults={'email': f'{name}@example.com', 'first_name': name.title()})
            if created:
                user.set_password('DocSpaceDemo123!')
                user.save(update_fields=['password'])
            users[name] = user
        if not Document.objects.filter(owner=users['alex']).exists():
            doc = Document.objects.create(owner=users['alex'], title='Welcome to DocSpace', content={'ops': [{'insert': 'Welcome to DocSpace'}, {'insert': '\n', 'attributes': {'header': 1}}, {'insert': 'A simple workspace for your team. Create a document, format text, and share it with a teammate.\n'}, {'insert': 'Try editing this document as Sarah.\n'}]})
            DocumentShare.objects.get_or_create(document=doc, shared_with=users['sarah'])
        self.stdout.write(self.style.SUCCESS('Demo accounts ready: alex, sarah, john. Password for newly created accounts: DocSpaceDemo123!'))
