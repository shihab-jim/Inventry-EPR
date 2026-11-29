from django.db.models import F
from .models import Product


def navigation(request):
    if not request.user.is_authenticated:
        return {}
    name = request.user.get_full_name() or request.user.username
    if len(name) > 18:
        name = name[:15] + "..."
    role = "Administrator" if request.user.is_staff else "Viewer"
    return {
        "nav_low_stock_count": Product.objects.filter(
            is_active=True, current_stock__lte=F("reorder_level")
        ).count(),
        "nav_user_name": name,
        "nav_user_role": role,
    }
