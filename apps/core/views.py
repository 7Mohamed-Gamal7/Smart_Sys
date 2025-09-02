from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.db.models import Count
from apps.hr.models import Employee, Department, Job

@login_required
def dashboard_view(request):
    """لوحة التحكم الرئيسية"""
    
    # إحصائيات سريعة
    stats = {
        'total_employees': Employee.objects.filter(employment_status='Active').count(),
        'total_departments': Department.objects.filter(is_active=True).count(),
        'total_jobs': Job.objects.filter(is_active=True).count(),
        'new_employees_this_month': Employee.objects.filter(
            hire_date__month=timezone.now().month,
            hire_date__year=timezone.now().year
        ).count() if 'timezone' in globals() else 0,
    }
    
    # الموظفون الجدد
    recent_employees = Employee.objects.filter(
        employment_status='Active'
    ).order_by('-hire_date')[:5]
    
    # الأقسام وعدد الموظفين
    departments_stats = Department.objects.filter(
        is_active=True
    ).annotate(
        employee_count=Count('employee')
    ).order_by('-employee_count')[:5]
    
    context = {
        'stats': stats,
        'recent_employees': recent_employees,
        'departments_stats': departments_stats,
    }
    
    return render(request, 'core/dashboard.html', context)