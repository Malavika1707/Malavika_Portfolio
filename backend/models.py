from django.db import models


class SiteSettings(models.Model):
    """Singleton model for site-wide settings (header, footer, social links, meta)."""
    site_name = models.CharField(max_length=200, default="Portfolio")
    site_tagline = models.CharField(
        max_length=300, blank=True,
        help_text="Short tagline shown in footer"
    )
    meta_description = models.TextField(
        blank=True,
        help_text="Default meta description for SEO"
    )
    meta_keywords = models.CharField(max_length=500, blank=True)

    # Footer contact info
    address_line1 = models.CharField(max_length=200, blank=True)
    address_line2 = models.CharField(max_length=200, blank=True)
    address_line3 = models.CharField(max_length=200, blank=True)
    footer_phone = models.CharField(max_length=30, blank=True)
    footer_email = models.EmailField(blank=True)

    # Social links
    linkedin_url = models.URLField(blank=True)
    github_url = models.URLField(blank=True)
    instagram_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)
    facebook_url = models.URLField(blank=True)

    class Meta:
        verbose_name = "Site Settings"
        verbose_name_plural = "Site Settings"

    def __str__(self):
        return self.site_name

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1)
        return obj


class HomeContent(models.Model):
    """Main personal info — singleton (id=1)."""
    name = models.CharField(max_length=100)
    role = models.CharField(max_length=200)
    hero_subtitle = models.TextField(
        blank=True,
        help_text="Short intro text displayed in hero section"
    )
    profile_image = models.ImageField(
        upload_to='profile/', blank=True, null=True,
        help_text="Main profile/headshot image"
    )

    # About section
    about_title = models.CharField(max_length=200, default="About Me")
    about_paragraph1 = models.TextField(
        default="Describe your background, education, and career focus."
    )
    about_paragraph2 = models.TextField(
        blank=True,
        default="Describe your interests, goals, and what drives you."
    )
    about_image = models.ImageField(
        upload_to='profile/', blank=True, null=True,
        help_text="Image shown in About section"
    )

    # Personal details
    experience = models.CharField(max_length=100, default="Fresher")
    degree = models.CharField(max_length=100, default="MBA")
    location = models.CharField(max_length=100, default="Dubai, UAE")
    email = models.EmailField(default="email@example.com")
    phone = models.CharField(max_length=30, default="+971 XXXXXXXXX")
    availability = models.CharField(max_length=50, default="Open to Work")

    # Resume
    resume = models.FileField(
        upload_to='resumes/', blank=True, null=True,
        help_text="Upload resume PDF"
    )

    class Meta:
        verbose_name = "Home Content"
        verbose_name_plural = "Home Content"

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        self.pk = 1
        super().save(*args, **kwargs)

    @classmethod
    def load(cls):
        obj, _ = cls.objects.get_or_create(pk=1, defaults={
            'name': 'Your Name',
            'role': 'Your Professional Title',
        })
        return obj


class Skill(models.Model):
    name = models.CharField(max_length=100)
    home_content = models.ForeignKey(
        HomeContent, on_delete=models.CASCADE, related_name='skills'
    )

    def __str__(self):
        return self.name


class Education(models.Model):
    degree = models.CharField(max_length=200)
    institution = models.CharField(max_length=200)
    year_range = models.CharField(max_length=50)
    degree_level = models.CharField(max_length=100)
    home_content = models.ForeignKey(
        HomeContent, on_delete=models.CASCADE, related_name='educations'
    )

    class Meta:
        ordering = ['-id']

    def __str__(self):
        return f"{self.degree} - {self.institution}"


class Experience(models.Model):
    position = models.CharField(max_length=200)
    company = models.CharField(max_length=200)
    duration = models.CharField(max_length=100)
    description = models.TextField()
    home_content = models.ForeignKey(
        HomeContent, on_delete=models.CASCADE, related_name='experiences'
    )

    class Meta:
        ordering = ['-id']

    def __str__(self):
        return f"{self.position} at {self.company}"


class Project(models.Model):
    title = models.CharField(max_length=200)
    category = models.CharField(
        max_length=100, blank=True,
        help_text="Category for filtering (e.g., Management, Strategy)"
    )
    date = models.CharField(max_length=50)
    description = models.TextField()
    tech_stack = models.CharField(
        max_length=300, blank=True,
        help_text="Technologies/tools used"
    )
    image = models.ImageField(
        upload_to='projects/', blank=True, null=True,
        help_text="Project thumbnail/banner"
    )
    file = models.FileField(
        upload_to='projects/files/', blank=True, null=True,
        help_text="Optional project file attachment"
    )
    live_url = models.URLField(blank=True, help_text="Link to live project")

    class Meta:
        ordering = ['-id']

    def __str__(self):
        return self.title


class ContactMessage(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=30, blank=True)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.name} - {self.subject}"
