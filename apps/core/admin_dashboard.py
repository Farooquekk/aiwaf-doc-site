"""
Builds the stats and system health context used by the custom admin
dashboard (templates/admin/index.html). Kept separate from admin.py
so the checks can be unit tested or reused independently.
"""
import django
from django.conf import settings
from django.contrib.auth import get_user_model
from django.core.cache import cache
from django.db import connection
from django.db.migrations.executor import MigrationExecutor

User = get_user_model()


def _check_database():
    try:
        with connection.cursor() as cursor:
            cursor.execute('SELECT 1')
            cursor.fetchone()
        return {'label': 'Database', 'ok': True, 'detail': connection.settings_dict['ENGINE'].rsplit('.', 1)[-1]}
    except Exception as exc:
        return {'label': 'Database', 'ok': False, 'detail': str(exc)}


def _check_cache():
    try:
        cache.set('admin_health_check', 'ok', 5)
        ok = cache.get('admin_health_check') == 'ok'
        backend = settings.CACHES['default']['BACKEND'].rsplit('.', 1)[-1]
        return {'label': 'Cache', 'ok': ok, 'detail': backend}
    except Exception as exc:
        return {'label': 'Cache', 'ok': False, 'detail': str(exc)}


def _check_email():
    backend = settings.EMAIL_BACKEND.rsplit('.', 1)[-1]
    is_console = 'console' in settings.EMAIL_BACKEND
    return {
        'label': 'Email backend',
        'ok': not is_console,
        'detail': 'Console (dev only, no real emails sent)' if is_console else backend,
        'warning_only': is_console,
    }


def _check_debug():
    return {
        'label': 'Debug mode',
        'ok': not settings.DEBUG,
        'detail': 'ON - fine for development, must be OFF in production' if settings.DEBUG else 'OFF',
        'warning_only': settings.DEBUG,
    }


def _check_migrations():
    try:
        executor = MigrationExecutor(connection)
        plan = executor.migration_plan(executor.loader.graph.leaf_nodes())
        pending = len(plan)
        return {
            'label': 'Migrations',
            'ok': pending == 0,
            'detail': 'Up to date' if pending == 0 else f'{pending} pending migration(s)',
        }
    except Exception as exc:
        return {'label': 'Migrations', 'ok': False, 'detail': str(exc)}


def get_system_health():
    return [
        _check_database(),
        _check_cache(),
        _check_email(),
        _check_debug(),
        _check_migrations(),
    ]


def get_dashboard_stats():
    from allauth.account.models import EmailAddress
    from apps.accounts.models import ContactMessage, WaitlistEntry
    from apps.blog.models import BlogPost

    total_members = User.objects.count()
    verified_members = User.objects.filter(
        emailaddress__verified=True, emailaddress__primary=True
    ).distinct().count()

    return {
        'total_members': total_members,
        'verified_members': verified_members,
        'unverified_members': total_members - verified_members,
        'staff_members': User.objects.filter(is_staff=True).count(),
        'waitlist_count': WaitlistEntry.objects.count(),
        'unread_messages': ContactMessage.objects.filter(is_read=False).count(),
        'total_messages': ContactMessage.objects.count(),
        'published_posts': BlogPost.objects.filter(status=BlogPost.PUBLISHED).count(),
        'pending_posts': BlogPost.objects.filter(status=BlogPost.PENDING).count(),
        'draft_posts': BlogPost.objects.filter(status=BlogPost.DRAFT).count(),
    }


def get_recent_members(limit=6):
    members = []
    for u in User.objects.order_by('-date_joined')[:limit]:
        verified = u.emailaddress_set.filter(primary=True, verified=True).exists()
        members.append({
            'username': u.username,
            'email': u.email,
            'is_staff': u.is_staff,
            'is_superuser': u.is_superuser,
            'date_joined': u.date_joined,
            'verified': verified,
            'admin_url': f'/admin/auth/user/{u.pk}/change/',
        })
    return members


def get_signup_trend(days=14):
    """Real per-day signup counts for the last N days, oldest first."""
    from datetime import timedelta
    from django.utils import timezone

    today = timezone.localdate()
    counts = {(today - timedelta(days=i)): 0 for i in range(days - 1, -1, -1)}
    start = today - timedelta(days=days - 1)
    for u in User.objects.filter(date_joined__date__gte=start):
        d = timezone.localtime(u.date_joined).date()
        if d in counts:
            counts[d] += 1
    labels = [d.strftime('%b %d') for d in counts.keys()]
    values = list(counts.values())
    return {'labels': labels, 'values': values}


def get_engagement_trend(weeks=8):
    """Real weekly counts of posts published and waitlist signups, oldest first."""
    from datetime import timedelta
    from django.utils import timezone
    from apps.accounts.models import WaitlistEntry
    from apps.blog.models import BlogPost

    today = timezone.localdate()
    # Align to the start (Monday) of the current week, then walk back.
    this_week_start = today - timedelta(days=today.weekday())
    week_starts = [this_week_start - timedelta(weeks=i) for i in range(weeks - 1, -1, -1)]

    post_counts = {ws: 0 for ws in week_starts}
    for p in BlogPost.objects.filter(published_at__isnull=False):
        d = timezone.localtime(p.published_at).date()
        ws = d - timedelta(days=d.weekday())
        if ws in post_counts:
            post_counts[ws] += 1

    waitlist_counts = {ws: 0 for ws in week_starts}
    for w in WaitlistEntry.objects.all():
        d = timezone.localtime(w.created_at).date()
        ws = d - timedelta(days=d.weekday())
        if ws in waitlist_counts:
            waitlist_counts[ws] += 1

    labels = [ws.strftime('%b %d') for ws in week_starts]
    return {
        'labels': labels,
        'posts': list(post_counts.values()),
        'waitlist': list(waitlist_counts.values()),
    }


def get_dashboard_context():
    return {
        'aiwaf_stats': get_dashboard_stats(),
        'aiwaf_health': get_system_health(),
        'aiwaf_recent_members': get_recent_members(),
        'aiwaf_signup_trend': get_signup_trend(),
        'aiwaf_engagement_trend': get_engagement_trend(),
        'django_version': django.get_version(),
    }
