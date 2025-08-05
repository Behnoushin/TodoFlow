# -------------------   Django imports ------------------------
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
# -------------------   Apps imports ------------------------
from .models import User, OTP

#############################################
#                User Admin                 #
#############################################

class UserAdmin(BaseUserAdmin):
    list_display = ["id", "username", "email", "is_staff", "is_active", "date_joined"]
    search_fields = ["email", "username"]
    ordering = ["id"]
    list_filter = ["is_staff", "is_superuser", "is_active", "date_joined"]
    readonly_fields = ["id", "last_login", "date_joined"]
    date_hierarchy = "date_joined"
    list_per_page = 20

    fieldsets = (
        (None, {"fields": ("email", "username", "password")}),
        ("Permissions", {"fields": ("is_active", "is_staff", "is_superuser", "groups", "user_permissions")}),
        ("Important dates", {"fields": ("last_login", "date_joined")}),
    )

    add_fieldsets = (
        (None, {
            "classes": ("wide",),
            "fields": ("email", "username", "password1", "password2"),
        }),
    )

#############################################
#                 OTP Admin                 #
#############################################

class OTPAdmin(admin.ModelAdmin):
    list_display = ["id", "user", "code", "created_at", "updated_at"]
    search_fields = ["user__email", "code"]
    ordering = ["-created_at"]
    list_filter = ["created_at"]
    readonly_fields = ["id", "created_at", "updated_at"]
    date_hierarchy = "created_at"
    list_per_page = 20


admin.site.register(User, UserAdmin)
admin.site.register(OTP, OTPAdmin)
