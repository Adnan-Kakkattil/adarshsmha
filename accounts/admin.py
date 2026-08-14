from django.contrib import admin
from django.contrib.auth.admin import UserAdmin
from .models import User


class CustomUserAdmin(UserAdmin):
    fieldsets = UserAdmin.fieldsets + (
        ('Role Info', {'fields': ('role', 'branch')}),
    )
    list_display = ('username', 'email', 'role', 'branch', 'is_staff')


admin.site.register(User, CustomUserAdmin)