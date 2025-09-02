from django.db import models
from django.utils.translation import gettext_lazy as _
from django.core.validators import RegexValidator

# جداول المراجع (Reference Tables)
class RefCountry(models.Model):
    """جدول الدول"""
    country_code = models.CharField(max_length=3, unique=True, verbose_name=_('كود الدولة'))
    country_name_ar = models.CharField(max_length=200, verbose_name=_('اسم الدولة بالعربية'))
    country_name_en = models.CharField(max_length=200, null=True, blank=True, verbose_name=_('اسم الدولة بالإنجليزية'))
    is_active = models.BooleanField(default=True, verbose_name=_('نشط'))

    class Meta:
        db_table = 'RefCountry'
        verbose_name = _('دولة')
        verbose_name_plural = _('الدول')

    def __str__(self):
        return self.country_name_ar

class RefGovernorate(models.Model):
    """جدول المحافظات"""
    country = models.ForeignKey(RefCountry, on_delete=models.CASCADE, verbose_name=_('الدولة'))
    gov_code = models.CharField(max_length=10, verbose_name=_('كود المحافظة'))
    gov_name_ar = models.CharField(max_length=200, verbose_name=_('اسم المحافظة بالعربية'))
    gov_name_en = models.CharField(max_length=200, null=True, blank=True, verbose_name=_('اسم المحافظة بالإنجليزية'))
    is_active = models.BooleanField(default=True, verbose_name=_('نشط'))

    class Meta:
        db_table = 'RefGovernorate'
        verbose_name = _('محافظة')
        verbose_name_plural = _('المحافظات')
        unique_together = ['country', 'gov_code']

    def __str__(self):
        return self.gov_name_ar

class RefMaritalStatus(models.Model):
    """جدول الحالة الاجتماعية"""
    code = models.CharField(max_length=20, unique=True, verbose_name=_('الكود'))
    name_ar = models.CharField(max_length=100, verbose_name=_('الاسم بالعربية'))
    name_en = models.CharField(max_length=100, null=True, blank=True, verbose_name=_('الاسم بالإنجليزية'))
    is_active = models.BooleanField(default=True, verbose_name=_('نشط'))

    class Meta:
        db_table = 'RefMaritalStatus'
        verbose_name = _('حالة اجتماعية')
        verbose_name_plural = _('الحالات الاجتماعية')

    def __str__(self):
        return self.name_ar

class RefReligion(models.Model):
    """جدول الديانات"""
    code = models.CharField(max_length=20, unique=True, verbose_name=_('الكود'))
    name_ar = models.CharField(max_length=100, verbose_name=_('الاسم بالعربية'))
    name_en = models.CharField(max_length=100, null=True, blank=True, verbose_name=_('الاسم بالإنجليزية'))
    is_active = models.BooleanField(default=True, verbose_name=_('نشط'))

    class Meta:
        db_table = 'RefReligion'
        verbose_name = _('ديانة')
        verbose_name_plural = _('الديانات')

    def __str__(self):
        return self.name_ar# الهيكل الت
نظيمي
class Company(models.Model):
    """جدول الشركات"""
    company_code = models.CharField(max_length=20, unique=True, verbose_name=_('كود الشركة'))
    name_ar = models.CharField(max_length=200, verbose_name=_('اسم الشركة بالعربية'))
    name_en = models.CharField(max_length=200, null=True, blank=True, verbose_name=_('اسم الشركة بالإنجليزية'))
    tax_number = models.CharField(max_length=50, null=True, blank=True, verbose_name=_('الرقم الضريبي'))
    commercial_reg_no = models.CharField(max_length=50, null=True, blank=True, verbose_name=_('رقم السجل التجاري'))
    country = models.ForeignKey(RefCountry, on_delete=models.SET_NULL, null=True, blank=True, verbose_name=_('الدولة'))
    gov_hq = models.ForeignKey(RefGovernorate, on_delete=models.SET_NULL, null=True, blank=True, verbose_name=_('محافظة المقر'))
    address = models.TextField(null=True, blank=True, verbose_name=_('العنوان'))
    phone = models.CharField(max_length=50, null=True, blank=True, verbose_name=_('الهاتف'))
    email = models.EmailField(null=True, blank=True, verbose_name=_('البريد الإلكتروني'))
    is_active = models.BooleanField(default=True, verbose_name=_('نشط'))

    class Meta:
        db_table = 'Company'
        verbose_name = _('شركة')
        verbose_name_plural = _('الشركات')

    def __str__(self):
        return self.name_ar

class Branch(models.Model):
    """جدول الفروع"""
    company = models.ForeignKey(Company, on_delete=models.CASCADE, verbose_name=_('الشركة'))
    branch_code = models.CharField(max_length=20, verbose_name=_('كود الفرع'))
    name_ar = models.CharField(max_length=200, verbose_name=_('اسم الفرع بالعربية'))
    name_en = models.CharField(max_length=200, null=True, blank=True, verbose_name=_('اسم الفرع بالإنجليزية'))
    country = models.ForeignKey(RefCountry, on_delete=models.SET_NULL, null=True, blank=True, verbose_name=_('الدولة'))
    governorate = models.ForeignKey(RefGovernorate, on_delete=models.SET_NULL, null=True, blank=True, verbose_name=_('المحافظة'))
    address = models.TextField(null=True, blank=True, verbose_name=_('العنوان'))
    phone = models.CharField(max_length=50, null=True, blank=True, verbose_name=_('الهاتف'))
    email = models.EmailField(null=True, blank=True, verbose_name=_('البريد الإلكتروني'))
    is_active = models.BooleanField(default=True, verbose_name=_('نشط'))

    class Meta:
        db_table = 'Branch'
        verbose_name = _('فرع')
        verbose_name_plural = _('الفروع')
        unique_together = ['company', 'branch_code']

    def __str__(self):
        return f"{self.company.name_ar} - {self.name_ar}"

class Department(models.Model):
    """جدول الأقسام"""
    company = models.ForeignKey(Company, on_delete=models.CASCADE, verbose_name=_('الشركة'))
    branch = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True, blank=True, verbose_name=_('الفرع'))
    dept_code = models.CharField(max_length=20, verbose_name=_('كود القسم'))
    name_ar = models.CharField(max_length=200, verbose_name=_('اسم القسم بالعربية'))
    name_en = models.CharField(max_length=200, null=True, blank=True, verbose_name=_('اسم القسم بالإنجليزية'))
    parent_dept = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True, verbose_name=_('القسم الأب'))
    is_active = models.BooleanField(default=True, verbose_name=_('نشط'))

    class Meta:
        db_table = 'Department'
        verbose_name = _('قسم')
        verbose_name_plural = _('الأقسام')
        unique_together = ['company', 'dept_code']

    def __str__(self):
        return self.name_ar

class RefJobGrade(models.Model):
    """جدول درجات الوظائف"""
    code = models.CharField(max_length=20, unique=True, verbose_name=_('الكود'))
    name_ar = models.CharField(max_length=100, verbose_name=_('الاسم بالعربية'))
    name_en = models.CharField(max_length=100, null=True, blank=True, verbose_name=_('الاسم بالإنجليزية'))
    min_salary = models.DecimalField(max_digits=18, decimal_places=2, null=True, blank=True, verbose_name=_('الحد الأدنى للراتب'))
    max_salary = models.DecimalField(max_digits=18, decimal_places=2, null=True, blank=True, verbose_name=_('الحد الأقصى للراتب'))
    is_active = models.BooleanField(default=True, verbose_name=_('نشط'))

    class Meta:
        db_table = 'RefJobGrade'
        verbose_name = _('درجة وظيفية')
        verbose_name_plural = _('الدرجات الوظيفية')

    def __str__(self):
        return self.name_ar

class Job(models.Model):
    """جدول الوظائف"""
    department = models.ForeignKey(Department, on_delete=models.CASCADE, verbose_name=_('القسم'))
    job_code = models.CharField(max_length=20, verbose_name=_('كود الوظيفة'))
    title_ar = models.CharField(max_length=200, verbose_name=_('المسمى الوظيفي بالعربية'))
    title_en = models.CharField(max_length=200, null=True, blank=True, verbose_name=_('المسمى الوظيفي بالإنجليزية'))
    job_grade = models.ForeignKey(RefJobGrade, on_delete=models.SET_NULL, null=True, blank=True, verbose_name=_('الدرجة الوظيفية'))
    is_active = models.BooleanField(default=True, verbose_name=_('نشط'))

    class Meta:
        db_table = 'Job'
        verbose_name = _('وظيفة')
        verbose_name_plural = _('الوظائف')
        unique_together = ['department', 'job_code']

    def __str__(self):
        return self.title_ar# الموظفين

class Employee(models.Model):
    """جدول الموظفين"""
    
    GENDER_CHOICES = [
        ('Male', _('ذكر')),
        ('Female', _('أنثى')),
    ]
    
    EMPLOYMENT_STATUS_CHOICES = [
        ('Active', _('نشط')),
        ('OnLeave', _('في إجازة')),
        ('Terminated', _('منتهي الخدمة')),
        ('Resigned', _('مستقيل')),
        ('Suspended', _('موقوف')),
    ]
    
    emp_code = models.CharField(max_length=20, unique=True, verbose_name=_('كود الموظف'))
    company = models.ForeignKey(Company, on_delete=models.CASCADE, verbose_name=_('الشركة'))
    branch = models.ForeignKey(Branch, on_delete=models.SET_NULL, null=True, blank=True, verbose_name=_('الفرع'))
    department = models.ForeignKey(Department, on_delete=models.SET_NULL, null=True, blank=True, verbose_name=_('القسم'))
    job = models.ForeignKey(Job, on_delete=models.SET_NULL, null=True, blank=True, verbose_name=_('الوظيفة'))
    direct_manager = models.ForeignKey('self', on_delete=models.SET_NULL, null=True, blank=True, verbose_name=_('المدير المباشر'))
    
    # البيانات الشخصية
    national_id = models.CharField(
        max_length=14, 
        null=True, 
        blank=True, 
        validators=[RegexValidator(r'^\d{10,14}$', _('رقم الهوية يجب أن يكون من 10 إلى 14 رقم'))],
        verbose_name=_('رقم الهوية')
    )
    first_name_ar = models.CharField(max_length=50, verbose_name=_('الاسم الأول بالعربية'))
    second_name_ar = models.CharField(max_length=50, null=True, blank=True, verbose_name=_('الاسم الثاني بالعربية'))
    name_en = models.CharField(max_length=100, null=True, blank=True, verbose_name=_('الاسم بالإنجليزية'))
    gender = models.CharField(max_length=10, choices=GENDER_CHOICES, null=True, blank=True, verbose_name=_('الجنس'))
    marital_status = models.ForeignKey(RefMaritalStatus, on_delete=models.SET_NULL, null=True, blank=True, verbose_name=_('الحالة الاجتماعية'))
    religion = models.ForeignKey(RefReligion, on_delete=models.SET_NULL, null=True, blank=True, verbose_name=_('الديانة'))
    country = models.ForeignKey(RefCountry, on_delete=models.SET_NULL, null=True, blank=True, verbose_name=_('الجنسية'))
    date_of_birth = models.DateField(null=True, blank=True, verbose_name=_('تاريخ الميلاد'))
    place_of_birth = models.CharField(max_length=100, null=True, blank=True, verbose_name=_('مكان الميلاد'))
    
    # معلومات الاتصال
    phone1 = models.CharField(max_length=50, null=True, blank=True, verbose_name=_('الهاتف الأول'))
    phone2 = models.CharField(max_length=50, null=True, blank=True, verbose_name=_('الهاتف الثاني'))
    email = models.EmailField(null=True, blank=True, verbose_name=_('البريد الإلكتروني'))
    address_line = models.TextField(null=True, blank=True, verbose_name=_('العنوان'))
    governorate = models.ForeignKey(RefGovernorate, on_delete=models.SET_NULL, null=True, blank=True, verbose_name=_('المحافظة'))
    
    # معلومات العمل
    special_needs = models.BooleanField(default=False, verbose_name=_('ذوي الاحتياجات الخاصة'))
    hire_date = models.DateField(null=True, blank=True, verbose_name=_('تاريخ التوظيف'))
    employment_status = models.CharField(max_length=30, choices=EMPLOYMENT_STATUS_CHOICES, default='Active', verbose_name=_('حالة التوظيف'))
    work_condition = models.CharField(max_length=50, null=True, blank=True, verbose_name=_('ظروف العمل'))
    
    # الصورة الشخصية
    employee_image = models.ImageField(upload_to='employees/images/', null=True, blank=True, verbose_name=_('الصورة الشخصية'))
    
    # تواريخ النظام
    created_at = models.DateTimeField(auto_now_add=True, verbose_name=_('تاريخ الإنشاء'))
    updated_at = models.DateTimeField(auto_now=True, verbose_name=_('تاريخ التحديث'))

    class Meta:
        db_table = 'Employee'
        verbose_name = _('موظف')
        verbose_name_plural = _('الموظفون')

    def __str__(self):
        full_name = f"{self.first_name_ar}"
        if self.second_name_ar:
            full_name += f" {self.second_name_ar}"
        return f"{self.emp_code} - {full_name}"

    @property
    def full_name_ar(self):
        """الاسم الكامل بالعربية"""
        name = self.first_name_ar
        if self.second_name_ar:
            name += f" {self.second_name_ar}"
        return name

    @property
    def probation_end_date(self):
        """تاريخ انتهاء فترة التجربة"""
        if self.hire_date:
            from datetime import timedelta
            return self.hire_date + timedelta(days=90)
        return None