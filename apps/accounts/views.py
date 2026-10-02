from django.contrib import messages
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect

from apps.blog.models import BlogPost

from .models import Profile
from .forms import ProfileForm


@login_required
def dashboard(request):
    profile, _ = Profile.objects.get_or_create(user=request.user)

    if request.method == 'POST':
        form = ProfileForm(request.POST, instance=profile)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated.')
            return redirect('accounts:dashboard')
    else:
        form = ProfileForm(instance=profile)

    recent_posts = BlogPost.objects.filter(author=request.user).order_by('-id')[:3]

    return render(request, 'accounts/dashboard.html', {
        'form': form,
        'recent_posts': recent_posts,
    })
