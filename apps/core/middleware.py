from django.utils.deprecation import MiddlewareMixin

class ThemeMiddleware(MiddlewareMixin):
    """Middleware لإدارة المظهر"""
    
    def process_request(self, request):
        if request.user.is_authenticated:
            theme = request.user.theme_preference
        else:
            theme = request.session.get('theme', 'light')
        
        request.theme = theme
        return None