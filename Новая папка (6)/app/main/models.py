from django.db import models

class Dream(models.Model):
    CATEGORY_CHOICES = [
        ('Путешествия', 'Путешествия'),
        ('Покупки', 'Покупки'),
        ('Навыки', 'Навыки'),
        ('Другое', 'Другое'),
    ]

    title = models.CharField(max_length=200)
    description = models.TextField(blank=True, null=True)
    category = models.CharField(max_length=50, choices=CATEGORY_CHOICES)
    deadline = models.DateField(blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title