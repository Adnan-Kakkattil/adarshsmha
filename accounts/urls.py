from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('admin-dashboard/add-branch/', views.add_branch, name='add_branch'),
    path('branch-dashboard/', views.branch_dashboard, name='branch_dashboard'),
    path('branch-dashboard/<str:category>/', views.branch_category, name='branch_category'),
    path('logout/', views.logout_view, name='logout'),
]