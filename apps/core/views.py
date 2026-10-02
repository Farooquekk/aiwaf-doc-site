from django.contrib import messages
from django.shortcuts import render, redirect

from .forms import WaitlistForm, ContactForm


def homepage(request):
    return render(request, 'core/homepage.html')


def demo(request):
    return render(request, 'core/demo.html')


def roadmap(request):
    if request.method == 'POST':
        form = WaitlistForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "You're on the list - we'll email you when it ships.")
            return redirect('core:roadmap')
    else:
        form = WaitlistForm()
    return render(request, 'core/roadmap.html', {'form': form})


def community(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Message sent - we'll get back to you by email.")
            return redirect('core:community')
    else:
        form = ContactForm()
    return render(request, 'core/community.html', {'form': form})
