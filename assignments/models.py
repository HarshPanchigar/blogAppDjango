from django.db import models

class About(models.Model):
    about_heading = models.CharField(max_length=25)
    about_description = models.TextField(max_length=255)
    created_at = models.TimeField(auto_now_add=True)
    updated_at = models.TimeField(auto_now=True)
    
    class Meta:
        verbose_name = ("About")
        verbose_name_plural = ("About")

    def __str__(self):
        return self.about_heading


class SocialLinks(models.Model):

    platform = models.CharField(max_length=25)
    link = models.URLField(max_length=100)
    created_at = models.TimeField(auto_now_add=True)
    updated_at = models.TimeField(auto_now=True)

    class Meta:
        verbose_name = ("social_link")
        verbose_name_plural = ("social_links")

    def __str__(self):
        return self.platform
