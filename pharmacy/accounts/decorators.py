from functools import wraps
from django.http import HttpResponseForbidden


def admin_required(view_func):
    @wraps(view_func)
    def _wrapped(request, *args, **kwargs):
        user = request.user
        if not user.is_authenticated:
            from django.contrib.auth.views import redirect_to_login
            return redirect_to_login(next=request.get_full_path())
        profile = getattr(user, 'profile', None)
        if profile and profile.is_admin:
            return view_func(request, *args, **kwargs)
        return HttpResponseForbidden('Admin access required')
    return _wrapped