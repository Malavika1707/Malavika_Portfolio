from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, logout
from django.contrib.auth.models import User
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.conf import settings
from .models import (
    SiteSettings, HomeContent, Skill, Education,
    Experience, Project, ContactMessage,
)


def admin_login(request):
    if request.user.is_authenticated:
        return redirect('backend:dashboard')

    if request.method == 'POST':
        email = request.POST.get('email', '').strip()
        password = request.POST.get('password', '')

        if email == settings.ADMIN_EMAIL and password == settings.ADMIN_PASSWORD:
            user, _ = User.objects.get_or_create(
                username=email,
                defaults={'email': email, 'is_staff': True, 'is_superuser': True},
            )
            user.email = email
            user.is_staff = True
            user.is_superuser = True
            user.set_password(password)
            user.save()
            login(request, user, backend='django.contrib.auth.backends.ModelBackend')
            return redirect('backend:dashboard')

        messages.error(request, 'Invalid credentials.')

    return render(request, 'backend/login.html')


def admin_logout(request):
    logout(request)
    return redirect('backend:login')


@login_required(login_url='/backend/')
def dashboard(request):
    content = HomeContent.objects.first()
    projects_count = Project.objects.count()
    messages_count = ContactMessage.objects.count()
    return render(request, 'backend/dashboard.html', {
        'content': content,
        'projects_count': projects_count,
        'messages_count': messages_count,
        'active_page': 'dashboard',
    })


@login_required(login_url='/backend/')
def site_settings(request):
    obj = SiteSettings.load()
    if request.method == 'POST':
        obj.site_name = request.POST.get('site_name', obj.site_name)
        obj.site_tagline = request.POST.get('site_tagline', obj.site_tagline)
        obj.meta_description = request.POST.get('meta_description', obj.meta_description)
        obj.meta_keywords = request.POST.get('meta_keywords', obj.meta_keywords)
        obj.address_line1 = request.POST.get('address_line1', obj.address_line1)
        obj.address_line2 = request.POST.get('address_line2', obj.address_line2)
        obj.address_line3 = request.POST.get('address_line3', obj.address_line3)
        obj.footer_phone = request.POST.get('footer_phone', obj.footer_phone)
        obj.footer_email = request.POST.get('footer_email', obj.footer_email)
        obj.linkedin_url = request.POST.get('linkedin_url', obj.linkedin_url)
        obj.github_url = request.POST.get('github_url', obj.github_url)
        obj.instagram_url = request.POST.get('instagram_url', obj.instagram_url)
        obj.twitter_url = request.POST.get('twitter_url', obj.twitter_url)
        obj.facebook_url = request.POST.get('facebook_url', obj.facebook_url)
        obj.save()
        messages.success(request, 'Site settings updated.')
        return redirect('backend:site_settings')
    return render(request, 'backend/site_settings.html', {
        'settings': obj,
        'active_page': 'site_settings',
    })


def _get_home():
    obj, _ = HomeContent.objects.get_or_create(id=1, defaults={
        'name': 'Your Name',
        'role': 'Your Role',
    })
    return obj


@login_required(login_url='/backend/')
def homecontent(request):
    """Hero section only — name, role, hero subtitle, profile image."""
    content = _get_home()
    if request.method == 'POST':
        content.name = request.POST.get('name', content.name)
        content.role = request.POST.get('role', content.role)
        content.hero_subtitle = request.POST.get('hero_subtitle', content.hero_subtitle)
        if 'profile_image' in request.FILES:
            content.profile_image = request.FILES['profile_image']
        content.save()
        messages.success(request, 'Hero section updated.')
        return redirect('backend:homecontent')

    return render(request, 'backend/homecontent.html', {
        'content': content,
        'active_page': 'homecontent',
    })


@login_required(login_url='/backend/')
def aboutme(request):
    """About section + skills + separate about image."""
    content = _get_home()

    if request.method == 'POST':
        action = request.POST.get('action', 'update_about')

        if action == 'update_about':
            content.about_title = request.POST.get('about_title', content.about_title)
            content.about_paragraph1 = request.POST.get('about_paragraph1', content.about_paragraph1)
            content.about_paragraph2 = request.POST.get('about_paragraph2', content.about_paragraph2)
            content.experience = request.POST.get('experience', content.experience)
            content.degree = request.POST.get('degree', content.degree)
            content.location = request.POST.get('location', content.location)
            content.email = request.POST.get('email', content.email)
            content.phone = request.POST.get('phone', content.phone)
            content.availability = request.POST.get('availability', content.availability)
            if 'about_image' in request.FILES:
                content.about_image = request.FILES['about_image']
            content.save()
            messages.success(request, 'About section updated.')

        elif action == 'add_skill':
            skill_name = request.POST.get('skill_name', '').strip()
            if skill_name:
                Skill.objects.create(name=skill_name, home_content=content)
                messages.success(request, f'Skill "{skill_name}" added.')

        elif action == 'delete_skill':
            skill_id = request.POST.get('skill_id')
            Skill.objects.filter(id=skill_id, home_content=content).delete()
            messages.success(request, 'Skill removed.')

        return redirect('backend:aboutme')

    return render(request, 'backend/aboutme.html', {
        'content': content,
        'skills': content.skills.all(),
        'active_page': 'aboutme',
    })


@login_required(login_url='/backend/')
def resume(request):
    content = _get_home()
    if request.method == 'POST':
        action = request.POST.get('action', '')

        if action == 'upload_resume' and 'resume' in request.FILES:
            content.resume = request.FILES['resume']
            content.save()
            messages.success(request, 'Resume uploaded.')

        elif action == 'delete_resume':
            if content.resume:
                content.resume.delete(save=False)
            content.resume = None
            content.save()
            messages.success(request, 'Resume removed.')

        elif action == 'add_education':
            Education.objects.create(
                home_content=content,
                degree=request.POST.get('degree', ''),
                institution=request.POST.get('institution', ''),
                year_range=request.POST.get('year_range', ''),
                degree_level=request.POST.get('degree_level', ''),
            )
            messages.success(request, 'Education added.')

        elif action == 'delete_education':
            edu_id = request.POST.get('education_id')
            Education.objects.filter(id=edu_id, home_content=content).delete()
            messages.success(request, 'Education removed.')

        elif action == 'add_experience':
            Experience.objects.create(
                home_content=content,
                position=request.POST.get('position', ''),
                company=request.POST.get('company', ''),
                duration=request.POST.get('duration', ''),
                description=request.POST.get('description', ''),
            )
            messages.success(request, 'Experience added.')

        elif action == 'delete_experience':
            exp_id = request.POST.get('experience_id')
            Experience.objects.filter(id=exp_id, home_content=content).delete()
            messages.success(request, 'Experience removed.')

        return redirect('backend:resume')

    return render(request, 'backend/resume.html', {
        'content': content,
        'educations': content.educations.all(),
        'experiences': content.experiences.all(),
        'active_page': 'resume',
    })


@login_required(login_url='/backend/')
def portfolio(request):
    if request.method == 'POST':
        action = request.POST.get('action', '')

        if action == 'add_project':
            project = Project(
                title=request.POST.get('title', ''),
                category=request.POST.get('category', ''),
                date=request.POST.get('date', ''),
                description=request.POST.get('description', ''),
                tech_stack=request.POST.get('tech_stack', ''),
                live_url=request.POST.get('live_url', ''),
            )
            if 'image' in request.FILES:
                project.image = request.FILES['image']
            project.save()
            messages.success(request, 'Project added.')

        elif action == 'edit_project':
            project_id = request.POST.get('project_id')
            project = get_object_or_404(Project, id=project_id)
            project.title = request.POST.get('title', project.title)
            project.category = request.POST.get('category', project.category)
            project.date = request.POST.get('date', project.date)
            project.description = request.POST.get('description', project.description)
            project.tech_stack = request.POST.get('tech_stack', project.tech_stack)
            project.live_url = request.POST.get('live_url', project.live_url)
            if 'image' in request.FILES:
                project.image = request.FILES['image']
            project.save()
            messages.success(request, 'Project updated.')

        elif action == 'delete_project':
            project_id = request.POST.get('project_id')
            Project.objects.filter(id=project_id).delete()
            messages.success(request, 'Project deleted.')

        return redirect('backend:portfolio')

    projects = Project.objects.all().order_by('-id')
    return render(request, 'backend/portfolio.html', {
        'projects': projects,
        'active_page': 'portfolio',
    })


@login_required(login_url='/backend/')
def contact(request):
    contact_messages = ContactMessage.objects.all().order_by('-created_at')
    return render(request, 'backend/contact.html', {
        'contact_messages': contact_messages,
        'active_page': 'contact',
    })


@login_required(login_url='/backend/')
def delete_contact_message(request, pk):
    ContactMessage.objects.filter(id=pk).delete()
    messages.success(request, 'Message deleted.')
    return redirect('backend:contact')


def contact_submit(request):
    if request.method == 'POST':
        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        subject = request.POST.get('subject', '').strip()
        message_text = request.POST.get('message', '').strip()
        if name and email and subject and message_text:
            ContactMessage.objects.create(
                name=name,
                email=email,
                phone=request.POST.get('phone', ''),
                subject=subject,
                message=message_text,
            )
            messages.success(request, 'Your message has been sent. Thank you!')
        else:
            messages.error(request, 'Please fill in all required fields.')
    return redirect('index')
