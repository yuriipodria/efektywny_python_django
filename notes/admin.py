from django.contrib import admin
from django_mptt_admin.admin import DjangoMpttAdmin

from .models import Note, Topic


@admin.register(Note)
class NoteAdmin(admin.ModelAdmin):
    list_display = ("title", "created_by", "created", "modified")


@admin.register(Topic)
class TopicAdmin(DjangoMpttAdmin):
    list_display = ("title", "parent", "public", "modified")
    list_editable = ("public",)
