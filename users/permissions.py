from rest_framework.permissions import BasePermission
from .models import CustomUser



class IsAdmin(BasePermission):
    """
    Faqat admin foydalanuvchilarga ruxsat beruvchi maxsus ruxsat sinfi
    """

    def has_permission(self, request, view):
        return request.user.role == CustomUser.ROLE_ADMIN   
    
