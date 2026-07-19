from django.shortcuts import render, redirect
from django.urls import reverse
from django.contrib import messages
from backend.models import SiteSettings, HomeContent, Skill, Education, Experience, Project, ContactMessage


def index(request):
    content, _ = HomeContent.objects.get_or_create(
        id=1,
        defaults={'name': 'Your Name', 'role': 'Professional'}
    )
    projects = Project.objects.all().order_by('-id')
    resume_url = content.resume.url if content.resume else None

    return render(request, 'frontend/index.html', {
        'home_content': content,
        'skills': content.skills.all(),
        'educations': content.educations.all(),
        'experiences': content.experiences.all(),
        'projects': projects,
        'resume_url': resume_url,
    })


def contact_submit(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        phone = request.POST.get('phone', '').strip()
        subject = request.POST.get('subject', '').strip()
        message_text = request.POST.get('message', '').strip()

        if name and email and subject and message_text:
            ContactMessage.objects.create(
                name=name,
                email=email,
                phone=phone,
                subject=subject,
                message=message_text,
            )
            messages.success(request, 'Your message has been sent successfully!')
        else:
            messages.error(request, 'Please fill in all required fields.')

    return redirect(reverse('index') + '#contact')


def privacy(request):
    return render(request, 'frontend/privacy.html')


def terms(request):
    return render(request, 'frontend/terms.html')


def handler404(request, exception):
    return render(request, 'frontend/404.html', status=404)
