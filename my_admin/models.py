from django.db import models



class Internship(models.Model):
    title = models.CharField(max_length=200)
    company_name = models.CharField(max_length=200)

    image = models.ImageField(
        upload_to='internship_images/',
        blank=True,
        null=True
    )

    qualification = models.CharField(max_length=200)

    location = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    stipend = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

    skills_required = models.TextField(
        blank=True,
        null=True
    )

    description = models.TextField(
        blank=True,
        null=True
    )

    application_deadline = models.DateField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title