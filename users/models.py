from django.db import models
from django.contrib.auth.models import User

class CustomUser(User):
    phone_number = models.CharField(max_length=20, blank=True)
    photo = models.ImageField(upload_to='users/', blank=True, null=True)
    bio = models.TextField(blank=True)
    GENDER = (
        ('М', 'М'),
        ('Ж', 'Ж'),
        ('Unknown', 'Unknown'),
    )
    gender = models.CharField(max_length=100, choices=GENDER, default='Unknown')

    def __str__(self):
        return self.username 