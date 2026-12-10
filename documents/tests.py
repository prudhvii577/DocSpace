import json
from django.contrib.auth import get_user_model
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import TestCase
from django.urls import reverse
from .models import Document, DocumentShare


class DocumentFlowTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        User = get_user_model()
        cls.owner = User.objects.create_user(username='owner', password='testpass')
        cls.editor_user = User.objects.create_user(username='editor', password='testpass')
        cls.other = User.objects.create_user(username='other', password='testpass')
        cls.doc = Document.objects.create(owner=cls.owner, title='Original')

    def save(self, title='Renamed', content=None):
        if content is None:
            content = {'ops': [{'insert': 'Hello', 'attributes': {'bold': True}}, {'insert': '\n', 'attributes': {'header': 2}}]}
        return self.client.post(reverse('save_document', args=[self.doc.pk]), json.dumps({'title': title, 'content': content}), content_type='application/json')

    def share(self, username='editor'):
        return self.client.post(reverse('share_document', args=[self.doc.pk]), {'username': username})

    def test_login_required_and_post_only(self):
        self.assertEqual(self.client.get(reverse('dashboard')).status_code, 302)
        self.client.force_login(self.owner)
        self.assertEqual(self.client.get(reverse('create_document')).status_code, 405)
        self.assertEqual(self.client.get(reverse('save_document', args=[self.doc.pk])).status_code, 405)

    def test_create_save_reopen_preserves_formatting(self):
        self.client.force_login(self.owner)
        response = self.client.post(reverse('create_document'))
        created = Document.objects.exclude(pk=self.doc.pk).get()
        self.assertRedirects(response, reverse('editor', args=[created.pk]))
        self.assertEqual(created.owner, self.owner)
        self.assertEqual(self.save().status_code, 200)
        self.doc.refresh_from_db()
        self.assertEqual(self.doc.title, 'Renamed')
        self.assertEqual(self.doc.content['ops'][0]['attributes'], {'bold': True})
        self.assertContains(self.client.get(reverse('editor', args=[self.doc.pk])), 'Renamed')

    def test_share_and_shared_user_can_edit(self):
        self.client.force_login(self.owner)
        self.assertEqual(self.share().status_code, 302)
        self.share()
        self.assertEqual(DocumentShare.objects.count(), 1)
        self.client.force_login(self.editor_user)
        dashboard = self.client.get(reverse('dashboard'))
        self.assertIn(self.doc, dashboard.context['shared'])
        self.assertNotIn(self.doc, dashboard.context['owned'])
        self.assertEqual(self.client.get(reverse('editor', args=[self.doc.pk])).status_code, 200)
        self.assertEqual(self.save('Edited by teammate').status_code, 200)
        self.assertEqual(self.share('other').status_code, 403)
        self.doc.refresh_from_db()
        self.assertEqual(self.doc.title, 'Edited by teammate')

    def test_unauthorized_user_cannot_read_write_or_share(self):
        self.client.force_login(self.other)
        self.assertEqual(self.client.get(reverse('editor', args=[self.doc.pk])).status_code, 404)
        self.assertEqual(self.save().status_code, 404)
        self.assertEqual(self.share().status_code, 404)
        self.doc.refresh_from_db()
        self.assertEqual(self.doc.title, 'Original')

    def test_owner_can_revoke_access(self):
        share = DocumentShare.objects.create(document=self.doc, shared_with=self.editor_user)
        self.client.force_login(self.editor_user)
        url = reverse('revoke_share', args=[self.doc.pk, share.pk])
        self.assertEqual(self.client.post(url).status_code, 403)
        self.client.force_login(self.owner)
        self.assertEqual(self.client.post(url).status_code, 302)
        self.client.force_login(self.editor_user)
        self.assertEqual(self.client.get(reverse('editor', args=[self.doc.pk])).status_code, 404)
        self.assertEqual(self.save().status_code, 404)

    def test_valid_text_import(self):
        self.client.force_login(self.owner)
        response = self.client.post(reverse('import_document'), {'file': SimpleUploadedFile('notes.txt', b'First\r\nSecond', content_type='text/plain')})
        doc = Document.objects.get(title='notes')
        self.assertEqual(doc.content, {'ops': [{'insert': 'First\nSecond\n'}]})
        self.assertEqual(doc.owner, self.owner)
        self.assertRedirects(response, reverse('editor', args=[doc.pk]))

    def test_invalid_import_and_invalid_content(self):
        self.client.force_login(self.owner)
        for file in [SimpleUploadedFile('bad.pdf', b'test'), SimpleUploadedFile('bad.txt', b'\xff'), SimpleUploadedFile('big.txt', b'a' * (1024 * 1024 + 1))]:
            self.assertEqual(self.client.post(reverse('import_document'), {'file': file}).status_code, 302)
        self.assertEqual(Document.objects.count(), 1)
        self.assertEqual(self.save(title='  ').status_code, 400)
        self.assertEqual(self.save(content={'ops': [{'insert': {'image': 'https://example.com/image'}}]}).status_code, 400)
        self.assertEqual(self.save(content=[]).status_code, 400)

    def test_unknown_user_and_self_share_rejected(self):
        self.client.force_login(self.owner)
        self.share('missing')
        self.share('owner')
        self.assertFalse(DocumentShare.objects.exists())


    def test_owner_can_delete_document_and_shares(self):
        DocumentShare.objects.create(document=self.doc, shared_with=self.editor_user)
        self.client.force_login(self.owner)
        url = reverse('delete_document', args=[self.doc.pk])
        self.assertContains(self.client.get(reverse('editor', args=[self.doc.pk])), url)
        self.assertRedirects(self.client.post(url), reverse('dashboard'))
        self.assertFalse(Document.objects.filter(pk=self.doc.pk).exists())
        self.assertFalse(DocumentShare.objects.filter(document_id=self.doc.pk).exists())
        self.client.force_login(self.editor_user)
        self.assertEqual(self.client.get(reverse('editor', args=[self.doc.pk])).status_code, 404)

    def test_shared_and_unrelated_users_cannot_delete(self):
        DocumentShare.objects.create(document=self.doc, shared_with=self.editor_user)
        url = reverse('delete_document', args=[self.doc.pk])
        self.client.force_login(self.editor_user)
        self.assertNotContains(self.client.get(reverse('editor', args=[self.doc.pk])), url)
        self.assertEqual(self.client.post(url).status_code, 403)
        self.client.force_login(self.other)
        self.assertEqual(self.client.post(url).status_code, 404)
        self.assertTrue(Document.objects.filter(pk=self.doc.pk).exists())

    def test_delete_requires_login_and_post(self):
        url = reverse('delete_document', args=[self.doc.pk])
        self.assertEqual(self.client.post(url).status_code, 302)
        self.client.force_login(self.owner)
        self.assertEqual(self.client.get(url).status_code, 405)
        self.assertTrue(Document.objects.filter(pk=self.doc.pk).exists())
