import json
from pathlib import Path
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse, HttpResponseForbidden
from django.shortcuts import render, redirect
from django.views.decorators.http import require_GET, require_POST
from .models import Document, DocumentShare
from .forms import ImportForm, ShareForm
from .permissions import get_accessible_document
from .validation import validate_content, validate_title


@login_required
@require_GET
def dashboard(request):
    return render(request, 'documents/dashboard.html', {
        'owned': request.user.owned_documents.all(),
        'shared': Document.objects.filter(shares__shared_with=request.user).exclude(owner=request.user).select_related('owner'),
    })


@login_required
@require_POST
def create_document(request):
    doc = Document.objects.create(owner=request.user)
    return redirect('editor', pk=doc.pk)


@login_required
@require_POST
def import_document(request):
    form = ImportForm(request.POST, request.FILES)
    if not form.is_valid():
        for error in form.errors.get('file', []):
            messages.error(request, error)
        return redirect('dashboard')
    title = Path(form.cleaned_data['file'].name).stem.strip()[:160] or 'Imported document'
    text = form.text
    if not text.endswith('\n'):
        text += '\n'
    try:
        content = validate_content({'ops': [{'insert': text}]})
    except ValueError as exc:
        messages.error(request, str(exc))
        return redirect('dashboard')
    doc = Document.objects.create(owner=request.user, title=title, content=content)
    messages.success(request, 'Text file imported successfully.')
    return redirect('editor', pk=doc.pk)


@login_required
@require_GET
def editor(request, pk):
    doc = get_accessible_document(request.user, pk)
    is_owner = doc.owner_id == request.user.pk
    return render(request, 'documents/editor.html', {'doc': doc, 'is_owner': is_owner, 'shares': doc.shares.select_related('shared_with').all() if is_owner else []})


@login_required
@require_POST
def save_document(request, pk):
    doc = get_accessible_document(request.user, pk)
    if request.content_type != 'application/json':
        return JsonResponse({'error': 'Expected JSON.'}, status=400)
    try:
        payload = json.loads(request.body)
        if not isinstance(payload, dict):
            raise ValueError('Invalid request.')
        title = validate_title(payload.get('title'))
        content = validate_content(payload.get('content'))
    except (ValueError, UnicodeError, RecursionError) as exc:
        return JsonResponse({'error': str(exc) or 'Invalid document.'}, status=400)
    doc.title = title
    doc.content = content
    doc.save(update_fields=['title', 'content', 'updated_at'])
    return JsonResponse({'ok': True, 'title': doc.title, 'updated_at': doc.updated_at.isoformat()})


@login_required
@require_POST
def share_document(request, pk):
    doc = get_accessible_document(request.user, pk)
    if doc.owner_id != request.user.pk:
        return HttpResponseForbidden('Only the document owner can share it.')
    form = ShareForm(request.POST)
    if form.is_valid():
        user = form.cleaned_data['username']
        if user == request.user:
            messages.error(request, 'You already own this document.')
        else:
            _, created = DocumentShare.objects.get_or_create(document=doc, shared_with=user)
            messages.success(request, f'Shared with {user.username}.' if created else f'{user.username} already has access.')
    else:
        for error in form.errors.get('username', []):
            messages.error(request, error)
    return redirect('editor', pk=pk)


@login_required
@require_POST
def revoke_share(request, pk, share_id):
    doc = get_accessible_document(request.user, pk)
    if doc.owner_id != request.user.pk:
        return HttpResponseForbidden('Only the owner can revoke access.')
    doc.shares.filter(pk=share_id).delete()
    messages.success(request, 'Access removed.')
    return redirect('editor', pk=pk)


@login_required
@require_POST
def delete_document(request, pk):
    doc = get_accessible_document(request.user, pk)
    if doc.owner_id != request.user.pk:
        return HttpResponseForbidden('Only the document owner can delete it.')
    doc.delete()
    messages.success(request, 'Document deleted successfully.')
    return redirect('dashboard')
