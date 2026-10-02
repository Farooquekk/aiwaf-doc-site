from django.contrib import admin
from django.utils import timezone
from django.utils.html import format_html

from .models import BlogPost, Tag


def _status_badge(status):
    styles = {
        BlogPost.PUBLISHED: ('#dcfce7', '#16a34a', 'Published'),
        BlogPost.PENDING: ('#fef3c7', '#b45309', 'Pending review'),
        BlogPost.DRAFT: ('#f3f4f6', '#6b7280', 'Draft'),
    }
    bg, color, label = styles.get(status, ('#f3f4f6', '#6b7280', status))
    return format_html(
        '<span style="background:{};color:{};padding:2px 8px;border-radius:999px;'
        'font-size:11px;font-weight:600;">{}</span>',
        bg, color, label,
    )


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('name', 'slug', 'post_count')
    prepopulated_fields = {'slug': ('name',)}
    search_fields = ('name', 'slug')

    @admin.display(description='Posts')
    def post_count(self, obj):
        return obj.blogpost_set.count()


@admin.register(BlogPost)
class BlogPostAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'status_badge', 'published_at', 'tag_list')
    list_filter = ('status', 'tags', 'author')
    search_fields = ('title', 'content', 'excerpt')
    prepopulated_fields = {'slug': ('title',)}
    filter_horizontal = ('tags',)
    date_hierarchy = 'published_at'
    ordering = ('-published_at',)
    autocomplete_fields = ('author',)
    actions = ['approve_and_publish', 'send_back_to_draft']

    @admin.display(description='Status')
    def status_badge(self, obj):
        return _status_badge(obj.status)

    @admin.display(description='Tags')
    def tag_list(self, obj):
        return ', '.join(t.name for t in obj.tags.all())

    @admin.action(description='Approve & publish selected posts')
    def approve_and_publish(self, request, queryset):
        updated = 0
        for post in queryset.exclude(status=BlogPost.PUBLISHED):
            post.status = BlogPost.PUBLISHED
            if not post.published_at:
                post.published_at = timezone.now()
            post.save(update_fields=['status', 'published_at'])
            updated += 1
        self.message_user(request, f'{updated} post(s) published.')

    @admin.action(description='Send selected posts back to draft')
    def send_back_to_draft(self, request, queryset):
        updated = queryset.exclude(status=BlogPost.DRAFT).update(status=BlogPost.DRAFT)
        self.message_user(request, f'{updated} post(s) sent back to draft.')
