from django.urls import path
from . import views

app_name = 'backend'

urlpatterns = [
    path('', views.admin_login, name='login'),
    path('login/', views.admin_login, name='login_alt'),
    path('logout/', views.admin_logout, name='logout'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('site-settings/', views.site_settings, name='site_settings'),
    path('homecontent/', views.homecontent, name='homecontent'),
    path('aboutme/', views.aboutme, name='aboutme'),
    path('resume/', views.resume, name='resume'),
    path('portfolio/', views.portfolio, name='portfolio'),
    path('contact/', views.contact, name='contact'),
    path('contact/delete/<int:pk>/', views.delete_contact_message, name='delete_contact'),
    path('contact-submit/', views.contact_submit, name='contact_submit'),
]
