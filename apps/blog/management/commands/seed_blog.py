from django.contrib.auth import get_user_model
from django.core.management.base import BaseCommand
from django.utils import timezone

from apps.blog.models import BlogPost, Tag

User = get_user_model()

POSTS = [
    {
        "title": "AIWAF v2.0.0 released: IsolationForest anomaly detection",
        "slug": "aiwaf-v2-released",
        "excerpt": "The biggest release yet - a hybrid dataset, a full anomaly detection layer, and attack type identification in every block response.",
        "tags": ["release", "ml"],
        "content": """v2.0.0 is the biggest release since the project started. The headline change is the new **IsolationForest anomaly layer**, trained on your app's own traffic rather than a fixed signature list.

## What's new

- Hybrid dataset combining CSIC 2010 with synthetic attack traffic
- 12-layer defense pipeline, up from 8 in v1
- Attack type identification attached to every block response
- Flask and FastAPI middleware, same as before, no breaking changes

## Why anomaly detection matters

Signature-based rules only catch what they know about. IsolationForest doesn't need a signature - it flags requests that look statistically unlike your app's normal traffic, which is how it catches zero-day patterns that no rule engine has seen before.

```python
from fastapi import FastAPI
from aiwaf import AIWAFASGIMiddleware

app = FastAPI()
app.add_middleware(AIWAFASGIMiddleware)
```

Upgrade with `pip install --upgrade ai-based-waf`. See the [changelog](/versions/) for the full breakdown.
""",
    },
    {
        "title": "How the rule engine catches SQL injection before it reaches your ORM",
        "slug": "how-rule-engine-catches-sqli",
        "excerpt": "A walkthrough of the signature layer: tautology detection, UNION-based extraction, and blind SQLi timing patterns.",
        "tags": ["security", "internals"],
        "content": """SQL injection is still the most common attack AIWAF sees in the wild, which is why it's the first thing checked after rate limiting.

## Three detection strategies

1. **Tautology detection** - patterns like `' OR '1'='1` that always evaluate true
2. **UNION-based extraction** - attempts to append a second query to pull data from other tables
3. **Blind SQLi timing** - payloads designed to make the database sleep, used when the response doesn't leak data directly

## Why this runs before the ML layer

Rule-based checks are cheap - a few microseconds per request - so they run before anything statistical. Most SQLi attempts are caught here, and the ML classifier only sees what's left.

Read more in the [attack coverage reference](/docs/attacks/).
""",
    },
]


class Command(BaseCommand):
    help = "Seed the blog with sample posts for local development/demo purposes."

    def handle(self, *args, **options):
        author, _ = User.objects.get_or_create(
            username="aiwaf-team",
            defaults={"email": "team@aiwaf.dev"},
        )

        for entry in POSTS:
            tags = []
            for tag_name in entry["tags"]:
                tag, _ = Tag.objects.get_or_create(
                    slug=tag_name, defaults={"name": tag_name.capitalize()}
                )
                tags.append(tag)

            post, created = BlogPost.objects.update_or_create(
                slug=entry["slug"],
                defaults={
                    "title": entry["title"],
                    "excerpt": entry["excerpt"],
                    "content": entry["content"],
                    "author": author,
                    "status": BlogPost.PUBLISHED,
                    "published_at": timezone.now(),
                },
            )
            post.tags.set(tags)
            status = "created" if created else "updated"
            self.stdout.write(self.style.SUCCESS(f"{status}: {post.title}"))
