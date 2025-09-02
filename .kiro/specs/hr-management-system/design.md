# وثيقة تصميم نظام إدارة الموارد البشرية

## نظرة عامة

نظام إدارة شامل للموارد البشرية مبني على Django مع SQL Server، مصمم ليكون قابل للتوسع ومتعدد الشركات. النظام يدعم اللغة العربية كلغة أساسية مع إمكانية التبديل للإنجليزية، ويوفر واجهة مستخدم حديثة مع دعم الوضع النهاري والليلي.

## المعمارية

### البنية العامة

```
┌─────────────────────────────────────────────────────────────┐
│                    Presentation Layer                       │
│  ┌─────────────────┐  ┌─────────────────┐  ┌──────────────┐ │
│  │   Web Interface │  │   REST API      │  │   Admin      │ │
│  │   (Bootstrap 5) │  │   (DRF)         │  │   Interface  │ │
│  └─────────────────┘  └─────────────────┘  └──────────────┘ │
└─────────────────────────────────────────────────────────────┘
                                │
┌─────────────────────────────────────────────────────────────┐
│                    Business Logic Layer                     │
│  ┌─────────────────┐  ┌─────────────────┐  ┌──────────────┐ │
│  │   HR Services   │  │  Auth Services  │  │   Core       │ │
│  │                 │  │                 │  │   Services   │ │
│  └─────────────────┘  └─────────────────┘  └──────────────┘ │
└─────────────────────────────────────────────────────────────┘
                                │
┌─────────────────────────────────────────────────────────────┐
│                    Data Access Layer                        │
│  ┌─────────────────┐  ┌─────────────────┐  ┌──────────────┐ │
│  │   Django ORM    │  │   Raw SQL       │  │   Stored     │ │
│  │                 │  │   Queries       │  │   Procedures │ │
│  └─────────────────┘  └─────────────────┘  └──────────────┘ │
└─────────────────────────────────────────────────────────────┘
                                │
┌─────────────────────────────────────────────────────────────┐
│                    Database Layer                           │
│                    SQL Server 2019+                        │
└─────────────────────────────────────────────────────────────┘
```

### تطبيقات Django

1. **apps.core**: الوظائف الأساسية والمشتركة
2. **apps.accounts**: إدارة المستخدمين والمصادقة
3. **apps.hr**: إدارة الموارد البشرية
4. **apps.settings**: إعدادات النظام

## المكونات والواجهات

### 1. نظام المصادقة والأمان

#### مكونات المصادقة
- **CustomUser Model**: نموذج مستخدم مخصص يدعم الموظفين
- **Permission System**: نظام صلاحيات مرن ومتدرج
- **Session Management**: إدارة جلسات المستخدمين
- **Security Middleware**: حماية من الهجمات الشائعة

#### واجهات المصادقة
```python
# apps/accounts/services.py
class AuthenticationService:
    def authenticate_user(username: str, password: str) -> User
    def check_permission(user: User, permission: str) -> bool
    def create_user_session(user: User) -> dict
    def logout_user(user: User) -> bool

class PermissionService:
    def assign_permission(user: User, permission: str, level: str) -> bool
    def revoke_permission(user: User, permission: str) -> bool
    def get_user_permissions(user: User) -> list
```

### 2. إدارة الهيكل التنظيمي

#### مكونات الهيكل التنظيمي
- **Company Management**: إدارة الشركات المتعددة
- **Branch Management**: إدارة الفروع
- **Department Hierarchy**: الأقسام والأقسام الفرعية
- **Job Management**: إدارة الوظائف والدرجات

#### واجهات الهيكل التنظيمي
```python
# apps/hr/services/organizational.py
class OrganizationalService:
    def create_company(data: dict) -> Company
    def get_company_hierarchy(company_id: int) -> dict
    def create_department(data: dict) -> Department
    def get_department_tree(company_id: int) -> list
    def assign_employee_to_job(employee_id: int, job_id: int) -> bool
```

### 3. إدارة الموظفين

#### مكونات إدارة الموظفين
- **Employee Profile**: الملف الشخصي الشامل
- **Document Management**: إدارة المستندات والملفات
- **Address Management**: إدارة العناوين المتعددة
- **Bank Account Management**: إدارة الحسابات البنكية

#### واجهات إدارة الموظفين
```python
# apps/hr/services/employee.py
class EmployeeService:
    def create_employee(data: dict) -> Employee
    def update_employee(employee_id: int, data: dict) -> Employee
    def get_employee_profile(employee_id: int) -> dict
    def upload_employee_document(employee_id: int, document: File) -> bool
    def calculate_probation_end_date(hire_date: date) -> date

class DocumentService:
    def upload_document(employee_id: int, doc_type: str, file: File) -> Document
    def verify_document(document_id: int) -> bool
    def check_document_expiry() -> list
```

### 4. الجداول المرجعية

#### مكونات الجداول المرجعية
- **Geographic References**: الدول والمحافظات
- **HR References**: الحالات الاجتماعية، الديانات، أنواع الإجازات
- **Financial References**: البنوك، العملات، عناصر الراتب

#### واجهات الجداول المرجعية
```python
# apps/hr/services/reference.py
class ReferenceDataService:
    def get_countries(active_only: bool = True) -> QuerySet
    def get_governorates(country_id: int = None) -> QuerySet
    def create_reference_item(table: str, data: dict) -> Model
    def toggle_reference_status(table: str, item_id: int) -> bool
```

### 5. واجهة المستخدم

#### مكونات الواجهة
- **Theme System**: نظام المظاهر (نهاري/ليلي)
- **Responsive Design**: تصميم متجاوب
- **Arabic RTL Support**: دعم الكتابة من اليمين لليسار
- **Interactive Components**: مكونات تفاعلية

#### تقنيات الواجهة
- **Bootstrap 5**: إطار عمل CSS
- **jQuery**: مكتبة JavaScript
- **Chart.js**: الرسوم البيانية
- **DataTables**: جداول البيانات التفاعلية

### 6. إعدادات النظام

#### مكونات الإعدادات
- **System Configuration**: إعدادات النظام العامة
- **Database Settings**: إعدادات قاعدة البيانات
- **Backup Management**: إدارة النسخ الاحتياطية
- **User Preferences**: تفضيلات المستخدمين

#### واجهات الإعدادات
```python
# apps/settings/services.py
class SystemSettingsService:
    def get_system_settings() -> dict
    def update_system_settings(data: dict) -> bool
    def test_database_connection(config: dict) -> bool
    def create_backup() -> str
    def restore_backup(backup_file: str) -> bool
```

## نماذج البيانات

### نموذج البيانات الأساسي

```mermaid
erDiagram
    Company ||--o{ Branch : has
    Company ||--o{ Department : contains
    Branch ||--o{ Department : contains
    Department ||--o{ Job : has
    Department ||--o{ Department : "parent-child"
    
    RefCountry ||--o{ RefGovernorate : contains
    RefCountry ||--o{ Company : located_in
    RefGovernorate ||--o{ Company : headquarter
    
    Company ||--o{ Employee : employs
    Branch ||--o{ Employee : works_at
    Department ||--o{ Employee : assigned_to
    Job ||--o{ Employee : holds
    Employee ||--o{ Employee : manages
    
    Employee ||--o{ EmployeeDocument : has
    Employee ||--o{ EmployeeAddress : lives_at
    RefDocumentType ||--o{ EmployeeDocument : type_of
```

### نماذج البيانات المتقدمة

#### نموذج الموظف الشامل
```python
class Employee(models.Model):
    # البيانات الأساسية
    emp_code: str
    company: ForeignKey(Company)
    branch: ForeignKey(Branch)
    department: ForeignKey(Department)
    job: ForeignKey(Job)
    direct_manager: ForeignKey('self')
    
    # البيانات الشخصية
    national_id: str
    first_name_ar: str
    second_name_ar: str
    name_en: str
    gender: str
    marital_status: ForeignKey(RefMaritalStatus)
    religion: ForeignKey(RefReligion)
    country: ForeignKey(RefCountry)
    date_of_birth: date
    
    # معلومات الاتصال
    phone1: str
    phone2: str
    email: str
    address_line: str
    governorate: ForeignKey(RefGovernorate)
    
    # معلومات العمل
    hire_date: date
    employment_status: str
    work_condition: str
    employee_image: ImageField
    
    @property
    def probation_end_date(self) -> date
    @property
    def full_name_ar(self) -> str
```

#### نموذج المستندات
```python
class EmployeeDocument(models.Model):
    employee: ForeignKey(Employee)
    document_type: ForeignKey(RefDocumentType)
    doc_number: str
    issue_date: date
    expiry_date: date
    file_content: FileField
    is_verified: bool
    notes: str
```

## معالجة الأخطاء

### استراتيجية معالجة الأخطاء

1. **أخطاء التحقق من صحة البيانات**
   - استخدام Django Forms validation
   - رسائل خطأ مخصصة باللغة العربية
   - التحقق من صحة البيانات على مستوى النموذج

2. **أخطاء قاعدة البيانات**
   - معالجة أخطاء الاتصال
   - التعامل مع القيود والفهارس
   - إعادة المحاولة التلقائية

3. **أخطاء الأمان**
   - تسجيل محاولات الوصول غير المصرح بها
   - حماية من CSRF و XSS
   - تشفير البيانات الحساسة

### مكونات معالجة الأخطاء

```python
# apps/core/exceptions.py
class HRSystemException(Exception):
    """استثناء أساسي لنظام الموارد البشرية"""
    pass

class ValidationError(HRSystemException):
    """خطأ في التحقق من صحة البيانات"""
    pass

class PermissionDeniedError(HRSystemException):
    """خطأ في الصلاحيات"""
    pass

# apps/core/middleware.py
class ErrorHandlingMiddleware:
    def process_exception(self, request, exception):
        # تسجيل الأخطاء
        # إرسال رسائل خطأ مناسبة
        # إعادة توجيه للصفحات المناسبة
```

## استراتيجية الاختبار

### أنواع الاختبارات

1. **اختبارات الوحدة (Unit Tests)**
   - اختبار النماذج والخدمات
   - اختبار الدوال المساعدة
   - اختبار التحقق من صحة البيانات

2. **اختبارات التكامل (Integration Tests)**
   - اختبار التفاعل مع قاعدة البيانات
   - اختبار الواجهات البرمجية
   - اختبار تدفق العمليات

3. **اختبارات الواجهة (UI Tests)**
   - اختبار النماذج والصفحات
   - اختبار التفاعل مع المستخدم
   - اختبار الاستجابة

### إطار عمل الاختبارات

```python
# tests/test_employee_service.py
class EmployeeServiceTest(TestCase):
    def setUp(self):
        self.company = Company.objects.create(...)
        self.department = Department.objects.create(...)
        
    def test_create_employee(self):
        # اختبار إنشاء موظف جديد
        pass
        
    def test_employee_probation_calculation(self):
        # اختبار حساب فترة التجربة
        pass

# tests/test_authentication.py
class AuthenticationTest(TestCase):
    def test_user_login(self):
        # اختبار تسجيل الدخول
        pass
        
    def test_permission_check(self):
        # اختبار الصلاحيات
        pass
```

### أدوات الاختبار

- **Django TestCase**: للاختبارات الأساسية
- **Factory Boy**: لإنشاء بيانات الاختبار
- **Coverage.py**: لقياس تغطية الكود
- **Selenium**: لاختبارات الواجهة

## الأمان والأداء

### إجراءات الأمان

1. **حماية البيانات**
   - تشفير كلمات المرور
   - حماية البيانات الحساسة
   - تسجيل العمليات الحساسة

2. **التحكم في الوصول**
   - نظام صلاحيات متدرج
   - جلسات آمنة
   - حماية من الهجمات

3. **مراجعة الأنشطة**
   - تسجيل جميع العمليات
   - تتبع تغييرات البيانات
   - تقارير الأمان

### تحسين الأداء

1. **قاعدة البيانات**
   - فهرسة الجداول المناسبة
   - تحسين الاستعلامات
   - استخدام الإجراءات المخزنة

2. **التخزين المؤقت**
   - تخزين البيانات المرجعية
   - تخزين نتائج الاستعلامات
   - تخزين الجلسات

3. **الواجهة الأمامية**
   - ضغط الملفات الثابتة
   - تحميل البيانات تدريجياً
   - تحسين الصور

```python
# apps/core/cache.py
class CacheService:
    @staticmethod
    def get_reference_data(table_name: str):
        cache_key = f"ref_data_{table_name}"
        data = cache.get(cache_key)
        if not data:
            data = ReferenceDataService.get_table_data(table_name)
            cache.set(cache_key, data, timeout=3600)
        return data
```

## التكامل مع SQL Server

### استراتيجية التكامل

1. **استخدام الجداول الموجودة**
   - ربط نماذج Django بالجداول الحالية
   - الحفاظ على أسماء الجداول والأعمدة
   - استخدام db_table في Meta classes

2. **الإجراءات المخزنة**
   - استدعاء إجراءات ترحيل البيانات
   - استخدام إجراءات حساب الإجازات
   - تنفيذ العمليات المعقدة

3. **المشغلات (Triggers)**
   - الاستفادة من مشغل التدقيق الموجود
   - تسجيل التغييرات تلقائياً
   - ضمان سلامة البيانات

### تنفيذ التكامل

```python
# apps/hr/models.py
class Employee(models.Model):
    class Meta:
        db_table = 'Employee'  # استخدام الجدول الموجود
        
# apps/hr/services/migration.py
class MigrationService:
    @staticmethod
    def migrate_old_employees():
        with connection.cursor() as cursor:
            cursor.execute("EXEC dbo.usp_MigrateEmployeeData")
            
    @staticmethod
    def accrue_monthly_leave():
        with connection.cursor() as cursor:
            cursor.execute("EXEC dbo.usp_AccrueMonthlyLeave")
```

## خطة النشر

### بيئات النشر

1. **بيئة التطوير (Development)**
   - قاعدة بيانات محلية
   - إعدادات التطوير
   - أدوات التطوير

2. **بيئة الاختبار (Testing)**
   - قاعدة بيانات الاختبار
   - بيانات تجريبية
   - اختبارات شاملة

3. **بيئة الإنتاج (Production)**
   - قاعدة بيانات الإنتاج
   - إعدادات الأمان
   - مراقبة الأداء

### متطلبات النشر

```python
# requirements/production.txt
Django==4.2.7
django-mssql-backend==2.8.1
Pillow==10.1.0
python-decouple==3.8
django-crispy-forms==2.1
crispy-bootstrap5==0.7
django-widget-tweaks==1.5.0
whitenoise==6.6.0
gunicorn==21.2.0
```

### إعدادات الإنتاج

```python
# config/settings/production.py
DEBUG = False
ALLOWED_HOSTS = ['your-domain.com']

DATABASES = {
    'default': {
        'ENGINE': 'mssql',
        'NAME': config('PROD_DB_NAME'),
        'USER': config('PROD_DB_USER'),
        'PASSWORD': config('PROD_DB_PASSWORD'),
        'HOST': config('PROD_DB_HOST'),
        'PORT': config('PROD_DB_PORT'),
        'OPTIONS': {
            'driver': 'ODBC Driver 17 for SQL Server',
            'extra_params': 'Encrypt=yes;TrustServerCertificate=no',
        },
    }
}

# إعدادات الأمان
SECURE_SSL_REDIRECT = True
SECURE_HSTS_SECONDS = 31536000
SECURE_HSTS_INCLUDE_SUBDOMAINS = True
SECURE_HSTS_PRELOAD = True
```