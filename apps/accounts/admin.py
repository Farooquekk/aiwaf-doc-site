from django.contrib import admin
from django.contrib.auth import get_user_model
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin
from django.utils.html import format_html

from .models import ContactMessage, Profile, WaitlistEntry

User = get_user_model()


def _badge(text, ok):
    color = '#16a34a' if ok else '#dc2626'
    bg = '#dcfce7' if ok else '#fee2e2'
    return format_html(
        '<span style="background:{};color:{};padding:2px 8px;border-radius:999px;'
        'font-size:11px;font-weight:600;">{}</span>',
        bg, color, text,
    )


class ProfileInline(admin.StackedInline):
    model = Profile
    can_delete = False
    verbose_name_plural = 'Profile'
    fk_name = 'user'


class AIWAFUserAdmin(DjangoUserAdmin):
    inlines = [ProfileInline]
    list_display = (
        'username', 'email', 'verified_badge', 'is_staff_badge',
        'is_active', 'date_joined', 'last_login',
    )
    list_filter = ('is_staff', 'is_superuser', 'is_active', 'date_joined')
    search_fields = ('username', 'email', 'first_name', 'last_name')
    ordering = ('-date_joined',)

    @admin.display(description='Email verified')
    def verified_badge(self, obj):
        is_verified = obj.emailaddress_set.filter(primary=True, verified=True).exists()
        return _badge('Verified', True) if is_verified else _badge('Unverified', False)

    @admin.display(description='Role')
    def is_staff_badge(self, obj):
        if obj.is_superuser:
            return _badge('Superuser', True)
        if obj.is_staff:
            return _badge('Staff', True)
        return _badge('Member', False)


admin.site.unregister(User)
admin.site.register(User, AIWAFUserAdmin)


@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'company', 'bio_preview')
    search_fields = ('user__username', 'user__email', 'company', 'bio')
    autocomplete_fields = ('user',)

    @admin.display(description='Bio')
    def bio_preview(self, obj):
        return (obj.bio[:60] + '...') if len(obj.bio) > 60 else obj.bio


@admin.register(WaitlistEntry)
class WaitlistEntryAdmin(admin.ModelAdmin):
    list_display = ('email', 'version_interest', 'created_at')
    list_filter = ('version_interest', 'created_at')
    search_fields = ('email',)
    date_hierarchy = 'created_at'
    ordering = ('-created_at',)


@admin.register(ContactMessage)
class ContactMessageAdmin(admin.ModelAdmin):
    list_display = ('subject', 'name', 'email', 'read_badge', 'created_at')
    list_filter = ('is_read', 'created_at')
    search_fields = ('name', 'email', 'subject', 'message')
    date_hierarchy = 'created_at'
    ordering = ('-created_at',)
    actions = ['mark_as_read', 'mark_as_unread']
    readonly_fields = ('name', 'email', 'subject', 'message', 'created_at')

    @admin.display(description='Status')
    def read_badge(self, obj):
        return _badge('Read', True) if obj.is_read else _badge('Unread', False)

    @admin.action(description='Mark selected messages as read')
    def mark_as_read(self, request, queryset):
        updated = queryset.update(is_read=True)
        self.message_user(request, f'{updated} message(s) marked as read.')

    @admin.action(description='Mark selected messages as unread')
    def mark_as_unread(self, request, queryset):
        updated = queryset.update(is_read=False)
        self.message_user(request, f'{updated} message(s) marked as unread.')
