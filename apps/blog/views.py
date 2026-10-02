import mistune
from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.http import Http404
from django.shortcuts import get_object_or_404, redirect, render
from django.utils import timezone
from django.utils.safestring import mark_safe
from django.utils.text import slugify

from .forms import BlogPostForm
from .models import BlogPost, Tag

_markdown = mistune.create_markdown(
    escape=True,
    plugins=['table', 'strikethrough', 'footnotes'],
)


def index(request):
    posts = BlogPost.objects.filter(status=BlogPost.PUBLISHED).order_by('-published_at')
    tag_slug = request.GET.get('tag')
    if tag_slug:
        posts = posts.filter(tags__slug=tag_slug)
    tags = Tag.objects.all()
    return render(request, 'blog/index.html', {
        'posts': posts,
        'tags': tags,
        'active_tag': tag_slug,
    })


def detail(request, slug):
    post = get_object_or_404(BlogPost, slug=slug)
    is_owner = request.user.is_authenticated and post.author_id == request.user.id
    if post.status != BlogPost.PUBLISHED and not is_owner and not request.user.is_staff:
        raise Http404
    rendered = mark_safe(_markdown(post.content))
    return render(request, 'blog/detail.html', {
        'post': post,
        'rendered_content': rendered,
        'is_owner': is_owner,
        'is_preview': post.status == BlogPost.DRAFT,
        'is_pending': post.status == BlogPost.PENDING,
    })


@login_required
def my_posts(request):
    posts = BlogPost.objects.filter(author=request.user).order_by('-id')
    return render(request, 'blog/my_posts.html', {'posts': posts})


def _unique_slug(title, exclude_pk=None):
    base = slugify(title)[:180] or 'post'
    slug = base
    n = 2
    qs = BlogPost.objects.all()
    if exclude_pk:
        qs = qs.exclude(pk=exclude_pk)
    while qs.filter(slug=slug).exists():
        slug = f'{base}-{n}'
        n += 1
    return slug


def _apply_status(post, wants_publish, user):
    """
    Staff publish instantly. Non-staff members go into the review queue,
    unless the post was already published (an edit to live content by its
    own author doesn't get pulled back offline).
    """
    if wants_publish:
        if user.is_staff or post.status == BlogPost.PUBLISHED:
            post.status = BlogPost.PUBLISHED
            if not post.published_at:
                post.published_at = timezone.now()
        else:
            post.status = BlogPost.PENDING
    else:
        post.status = BlogPost.DRAFT


def _status_message(post):
    if post.status == BlogPost.PUBLISHED:
        return 'Post published.'
    if post.status == BlogPost.PENDING:
        return 'Submitted for review. An admin will publish it once approved.'
    return 'Draft saved.'


@login_required
def post_create(request):
    if request.method == 'POST':
        form = BlogPostForm(request.POST, user=request.user)
        if form.is_valid():
            post = form.save(commit=False)
            post.author = request.user
            post.slug = _unique_slug(post.title)
            _apply_status(post, form.cleaned_data['publish'], request.user)
            post.save()
            form.save_m2m()
            messages.success(request, _status_message(post))
            return redirect('blog:my_posts')
    else:
        form = BlogPostForm(user=request.user)
    return render(request, 'blog/post_form.html', {'form': form, 'is_new': True})


@login_required
def post_edit(request, slug):
    post = get_object_or_404(BlogPost, slug=slug, author=request.user)
    if request.method == 'POST':
        form = BlogPostForm(request.POST, instance=post, user=request.user)
        if form.is_valid():
            updated = form.save(commit=False)
            _apply_status(updated, form.cleaned_data['publish'], request.user)
            updated.save()
            form.save_m2m()
            messages.success(request, _status_message(updated))
            return redirect('blog:my_posts')
    else:
        form = BlogPostForm(instance=post, user=request.user)
    return render(request, 'blog/post_form.html', {'form': form, 'is_new': False, 'post': post})
