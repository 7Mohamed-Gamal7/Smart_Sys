from apps.settings.models import SystemSettings, CompanyInfo

def theme_context(request):
    """إضافة معلومات المظهر للسياق"""
    theme = 'light'
    if hasattr(request, 'theme'):
        theme = request.theme
    elif request.user.is_authenticated:
        theme = request.user.theme_preference
    
    return {
        'current_theme': theme,
        'is_dark_theme': theme == 'dark'
    }

def company_context(request):
    """إضافة معلومات الشركة للسياق"""
    try:
        company_info = CompanyInfo.objects.first()
        system_settings = SystemSettings.objects.first()
    except:
        company_info = None
        system_settings = None
    
    return {
        'company_info': company_info,
        'system_settings': system_settings
    }