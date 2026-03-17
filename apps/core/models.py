from django.db import models


class SiteSettings(models.Model):
    site_name = models.CharField(max_length=200, default='Shri Gaurdas Ji Maharaj')
    tagline = models.CharField(max_length=500, blank=True, default='Spreading Divine Knowledge & Devotion')
    hero_image = models.ImageField(upload_to='site/', blank=True, null=True)
    hero_title = models.CharField(max_length=300, blank=True, default='Shri Gaurdas Ji Maharaj')
    hero_subtitle = models.CharField(max_length=500, blank=True, default='Spreading Divine Knowledge & Devotion')
    about_text = models.TextField(blank=True)
    featured_message = models.TextField(blank=True, help_text='Featured spiritual message shown on home page')
    contact_email = models.EmailField(blank=True)
    contact_phone = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    youtube_channel_url = models.URLField(blank=True)
    facebook_url = models.URLField(blank=True)
    instagram_url = models.URLField(blank=True)
    twitter_url = models.URLField(blank=True)

    class Meta:
        verbose_name = 'Site Settings'
        verbose_name_plural = 'Site Settings'

    def __str__(self):
        return self.site_name


class ContactMessage(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    subject = models.CharField(max_length=300)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    is_read = models.BooleanField(default=False)

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return f'{self.name} - {self.subject}'
