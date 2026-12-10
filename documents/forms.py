from pathlib import Path
from django import forms
from django.contrib.auth import get_user_model
from .validation import MAX_FILE_SIZE


class ImportForm(forms.Form):
    file = forms.FileField(allow_empty_file=False)

    def clean_file(self):
        file = self.cleaned_data['file']
        if Path(file.name).suffix.lower() != '.txt':
            raise forms.ValidationError('Only .txt files are supported.')
        if file.size > MAX_FILE_SIZE:
            raise forms.ValidationError('File must be 1 MB or smaller.')
        try:
            text = file.read().decode('utf-8-sig')
        except UnicodeDecodeError:
            raise forms.ValidationError('Choose a UTF-8 encoded text file.')
        if '\x00' in text:
            raise forms.ValidationError('Choose a valid plain text file.')
        self.text = text.replace('\r\n', '\n').replace('\r', '\n')
        return file


class ShareForm(forms.Form):
    username = forms.CharField(max_length=150)

    def clean_username(self):
        name = self.cleaned_data['username'].strip()
        try:
            return get_user_model().objects.get(username=name, is_active=True)
        except get_user_model().DoesNotExist:
            raise forms.ValidationError('No active user with that username was found.')
