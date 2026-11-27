from django.db import models


class Profile(models.Model):
    name = models.CharField(max_length=100)
    bio = models.CharField(max_length=200, blank=True)

    profile_picture = models.ImageField(
        upload_to='profile_pictures/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
