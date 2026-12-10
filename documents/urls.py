from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('documents/new/', views.create_document, name='create_document'),
    path('documents/import/', views.import_document, name='import_document'),
    path('documents/<int:pk>/', views.editor, name='editor'),
    path('documents/<int:pk>/save/', views.save_document, name='save_document'),
    path('documents/<int:pk>/delete/', views.delete_document, name='delete_document'),
    path('documents/<int:pk>/share/', views.share_document, name='share_document'),
    path('documents/<int:pk>/shares/<int:share_id>/revoke/', views.revoke_share, name='revoke_share'),
]
