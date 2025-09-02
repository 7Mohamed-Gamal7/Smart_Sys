from django.contrib.auth.models import AbstractUser
from django.db import models
from django.utils.translation import gettext_lazy as _

class User(AbstractUser):
    """نموذج المستخدم المخصص"""
    
    THEME_CHOICES = [
        ('light', _('الوضع النهاري')),
        ('dark', _('الوضع الليلي')),
    ]
    
    LANGUAGE_CHOICES = [
        ('ar', _('العربية')),
        ('en', _('English')),
    ]
    
    employee_id = models.IntegerField(
        verbose_name=_('رقم الموظف'),
        null=True,
        blank=True,
        unique=True
    )
    
    phone = models.CharField(
        max_length=20,
        verbose_name=_('رقم الهاتف'),
        blank=True
    )
    
    theme_preference = models.CharField(
        max_length=10,
        choices=THEME_CHOICES,
        default='light',
        verbose_name=_('المظهر المفضل')
    )
    
    language_preference = models.CharField(
        max_length=5,
        choices=LANGUAGE_CHOICES,
        default='ar',
        verbose_name=_('اللغة المفضلة')
    )
    
    is_hr_manager = models.BooleanField(
        default=False,
        verbose_name=_('مدير الموارد البشرية')
    )
    
    is_system_admin = models.BooleanField(
        default=False,
        verbose_name=_('مدير النظام')
    )
    
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_('تاريخ الإنشاء')
    )
    
    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name=_('تاريخ التحديث')
    )

    class Meta:
        verbose_name = _('مستخدم')
        verbose_name_plural = _('المستخدمون')
        db_table = 'auth_user'

    def __str__(self):
        return f"{self.get_full_name() or self.username}"

    def get_full_name(self):
        return f"{self.first_name} {self.last_name}".strip()


class UserPermission(models.Model):
    """صلاحيات المستخدمين"""
    
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='custom_permissions',
        verbose_name=_('المستخدم')
    )
    
    permission_code = models.CharField(
        max_length=100,
        verbose_name=_('كود الصلاحية')
    )
    
    can_view = models.BooleanField(
        default=True,
        verbose_name=_('يمكن العرض')
    )
    
    can_add = models.BooleanField(
        default=False,
        verbose_name=_('يمكن الإضافة')
    )
    
    can_edit = models.BooleanField(
        default=False,
        verbose_name=_('يمكن التعديل')
    )
    
    can_delete = models.BooleanField(
        default=False,
        verbose_name=_('يمكن الحذف')
    )

    class Meta:
        verbose_name = _('صلاحية مستخدم')
        verbose_name_plural = _('صلاحيات المستخدمين')
        unique_together = ['user', 'permission_code']