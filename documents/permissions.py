from django.db.models import Q
from django.shortcuts import get_object_or_404
from .models import Document


def accessible_documents(user):
    return Document.objects.filter(Q(owner=user) | Q(shares__shared_with=user)).distinct()


def get_accessible_document(user, pk):
    return get_object_or_404(accessible_documents(user).select_related('owner'), pk=pk)
