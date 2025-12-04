from django.db import models

# Create your models here.


class HeroSection(models.Model):
    title = models.CharField(max_length=100)
    decription = models.TextField()
    images = models.ImageField(upload_to="hero-section-images")
    is_active = models.BooleanField(default=False)

    def __str__(self):
        return self.title