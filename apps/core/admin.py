import types

from django.contrib import admin
from django.contrib.admin.sites import AdminSite

from .admin_dashboard import get_dashboard_context

admin.site.site_header = 'AIWAF Admin'
admin.site.site_title = 'AIWAF Admin'
admin.site.index_title = 'Dashboard'


def _dashboard_index(self, request, extra_context=None):
    extra_context = extra_context or {}
    extra_context.update(get_dashboard_context())
    return AdminSite.index(self, request, extra_context)


admin.site.index = types.MethodType(_dashboard_index, admin.site)
