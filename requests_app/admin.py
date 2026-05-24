from django.contrib import admin

from .models import (
    Attachments,
    Clients,
    Priorities,
    RequestComments,
    RequestHistory,
    Requests,
    RequestStatuses,
    Roles,
    Services,
    Users,
)


@admin.register(Roles)
class RoleAdmin(admin.ModelAdmin):
    search_fields = ('name',)


@admin.register(Users)
class UserAdmin(admin.ModelAdmin):
    list_display = ('username', 'email', 'role', 'is_active')
    search_fields = ('username', 'email', 'last_name', 'first_name')


@admin.register(Clients)
class ClientAdmin(admin.ModelAdmin):
    list_display = ('company_name', 'contact_person', 'email', 'phone')
    search_fields = ('company_name', 'contact_person', 'email')


@admin.register(Services)
class ServiceAdmin(admin.ModelAdmin):
    list_display = ('name', 'is_active', 'base_price')


@admin.register(RequestStatuses)
class RequestStatusAdmin(admin.ModelAdmin):
    search_fields = ('name',)


@admin.register(Priorities)
class PriorityAdmin(admin.ModelAdmin):
    list_display = ('name', 'level_value')


@admin.register(Requests)
class RequestAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'client', 'status', 'priority', 'created_at')
    list_filter = ('status', 'priority')
    search_fields = ('title', 'description', 'client__company_name')


@admin.register(RequestComments)
class RequestCommentAdmin(admin.ModelAdmin):
    list_display = ('request', 'user', 'created_at')


@admin.register(RequestHistory)
class RequestHistoryAdmin(admin.ModelAdmin):
    list_display = ('request', 'field_name', 'changed_by_user', 'changed_at')


@admin.register(Attachments)
class AttachmentAdmin(admin.ModelAdmin):
    list_display = ('file_name', 'request', 'uploaded_at')
