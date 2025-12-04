from django.db import models

# Create your models here.

class School(models.Model):
    name = models.CharField(max_length=50)
    address = models.TextField()
    logo = models.ImageField(upload_to='school_logos/')
    email = models.EmailField()
    phone = models.CharField(max_length=15, blank=True, null=True)
    website = models.URLField(blank=True, null=True)
    established_year = models.IntegerField(blank=True, null=True)
    principal_name = models.CharField(max_length=100, blank=True, null=True)
    total_students = models.IntegerField(default=0)
    total_staff = models.IntegerField(default=0)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        verbose_name_plural = "Schools"
        ordering = ['name']

    def __str__(self):
        return self.name
    
