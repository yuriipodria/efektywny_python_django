from django.conf import settings
from django.db import models
from django_extensions.db.models import TitleSlugDescriptionModel, TimeStampedModel

class Note(models.Model):
    title = models.CharField(max_length=200)
    content = models.TextField()
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="notes",
        null=True,
        blank=True,
    )

    def __str__(self):
        return self.title

class Topic(TitleSlugDescriptionModel, TimeStampedModel):
    def __str__(self):
        return self.title
