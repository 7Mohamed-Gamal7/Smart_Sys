from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.utils.translation import gettext_lazy as _
from .models import User, UserPermission

@admin.register(User)
class UserAdmin(BaseUserAdmin):
    """إدارة المستخدمين"""
    
    list_display = ('username', 'get_full_name', 'email', 'employee_id', 'is_staff', 'is_active', 'created_at')
    list_filter = ('is_staff', 'is_superuser', 'is_active', 'theme_preference', 'language_preference')
    search_fields = ('username', 'first_name', 'last_name', 'email', 'employee_id')
    ordering = ('-created_at',)
    
    fieldsets = BaseUserAdmin.fieldsets + (
        (_('معلومات إضافية'), {
            'fields': ('employee_id', 'phone', 'theme_preference', 'language_preference')
        }),
        (_('صلاحيات النظام'), {
            'fields': ('is_hr_manager', 'is_system_admin')
        }),
        (_('تواريخ مهمة'), {
            'fields': ('created_at', 'updated_at')
        }),
    )
    
    readonly_fields = ('created_at', 'updated_at')

@admin.register(UserPermission)
class UserPermissionAdmin(admin.ModelAdmin):
    """إدارة صلاحيات المستخدمين"""
    
    list_display = ('user', 'permission_code', 'can_view', 'can_add', 'can_edit', 'can_delete')
    list_filter = ('can_view', 'can_add', 'can_edit', 'can_delete', 'permission_code')
    search_fields = ('user__username', 'user__first_name', 'user__last_name', 'permission_code')
    list_editable = ('can_view', 'can_add', 'can_edit', 'can_delete')