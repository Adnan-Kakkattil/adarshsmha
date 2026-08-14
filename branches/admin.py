from django.contrib import admin

# Register your models here.
from django.contrib import admin
from .models import Branch


@admin.register(Branch)
class BranchAdmin(admin.ModelAdmin):
    list_display = ('name', 'branch_code', 'city', 'state', 'manager_name')
    search_fields = ('name', 'branch_code', 'city')