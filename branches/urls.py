from django.urls import path
from . import views

urlpatterns = [
    path('<int:branch_id>/', views.branch_detail, name='branch_detail'),
    path('<int:branch_id>/edit/', views.edit_branch, name='edit_branch'),
]