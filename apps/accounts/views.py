from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils.translation import gettext_lazy as _
from django.views.decorators.csrf import csrf_protect
from django.views.decorators.cache import never_cache
from .forms import CustomLoginForm, UserProfileForm
from .models import User

@csrf_protect
@never_cache
def login_view(request):
    """عرض تسجيل الدخول"""
    if request.user.is_authenticated:
        return redirect('core:dashboard')
    
    if request.method == 'POST':
        form = CustomLoginForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            
            # تذكرني
            if not form.cleaned_data.get('remember_me'):
                request.session.set_expiry(0)
            
            messages.success(request, _('تم تسجيل الدخول بنجاح'))
            next_url = request.GET.get('next', 'core:dashboard')
            return redirect(next_url)
        else:
            messages.error(request, _('اسم المستخدم أو كلمة المرور غير صحيحة'))
    else:
        form = CustomLoginForm()
    
    return render(request, 'accounts/login.html', {'form': form})

def logout_view(request):
    """تسجيل الخروج"""
    logout(request)
    messages.success(request, _('تم تسجيل الخروج بنجاح'))
    return redirect('accounts:login')

@login_required
def profile_view(request):
    """عرض وتحديث الملف الشخصي"""
    if request.method == 'POST':
        form = UserProfileForm(request.POST, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, _('تم تحديث الملف الشخصي بنجاح'))
            return redirect('accounts:profile')
    else:
        form = UserProfileForm(instance=request.user)
    
    return render(request, 'accounts/profile.html', {'form': form})

@login_required
def change_theme(request):
    """تغيير المظهر"""
    if request.method == 'POST':
        theme = request.POST.get('theme')
        if theme in ['light', 'dark']:
            request.user.theme_preference = theme
            request.user.save()
            messages.success(request, _('تم تغيير المظهر بنجاح'))
    
    return redirect(request.META.get('HTTP_REFERER', 'core:dashboard'))