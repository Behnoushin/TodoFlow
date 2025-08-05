# -------------------   Django imports ------------------------
from django.contrib import admin
# -------------------   Apps imports ------------------------
from .models import Category, Tag, Task, Comment

#############################################
#              Category Admin               #
#############################################

class CategoryAdmin(admin.ModelAdmin):
    list_display = ["id", "name", "user", "created_at", "updated_at"]
    search_fields = ["name", "user__username"]
    ordering = ["id"]
    list_filter = ["created_at", "user"]
    list_editable = ["name"]
    readonly_fields = ["id", "created_at", "updated_at"]
    date_hierarchy = "created_at"
    list_per_page = 20

#############################################
#                 Tag Admin                 #
#############################################

class TagAdmin(admin.ModelAdmin):
    list_display = ["id", "name", "user", "created_at", "updated_at"]
    search_fields = ["name", "user__username"]
    ordering = ["id"]
    list_filter = ["created_at", "user"]
    list_editable = ["name"]
    readonly_fields = ["id", "created_at", "updated_at"]
    date_hierarchy = "created_at"
    list_per_page = 20

#############################################
#                 Task Admin                #
#############################################

class TaskAdmin(admin.ModelAdmin):
    list_display = [
        "id",
        "title",
        "user",
        "category",
        "priority",
        "status", 
        "deadline", 
        "is_done", 
        "is_archived", 
        "created_at", 
        "updated_at"
    ]
    search_fields = ["title", "user__username", "category__name"]
    ordering = ["id"]
    list_filter = ["priority", "status", "is_done", "is_archived", "category", "created_at"]
    list_editable = ["priority", "status", "is_done", "is_archived"]
    readonly_fields = ["id", "created_at", "updated_at", "attachment"]
    date_hierarchy = "created_at"
    filter_horizontal = ["shared_with", "tags"] 
    list_per_page = 20

#############################################
#              Comment Admin               #
#############################################

class CommentAdmin(admin.ModelAdmin):
    list_display = ["id", "task", "user", "created_at", "updated_at"]
    search_fields = ["content", "user__username", "task__title"]
    ordering = ["id"]
    list_filter = ["created_at", "user"]
    readonly_fields = ["id", "created_at", "updated_at"]
    date_hierarchy = "created_at"
    list_per_page = 20


admin.site.register(Category, CategoryAdmin)
admin.site.register(Tag, TagAdmin)
admin.site.register(Task, TaskAdmin)
admin.site.register(Comment, CommentAdmin)
