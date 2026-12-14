from django.urls import path
from . import views

urlpatterns = [
    path("", views.NoteListView.as_view(), name="note-list"),
    path("signup/", views.SignUpView.as_view(), name="signup"),
    path("notes/add/", views.NoteCreateView.as_view(), name="note-add"),
    path("notes/<int:pk>/edit/", views.NoteUpdateView.as_view(), name="note-edit"),
    path("notes/<int:pk>/delete/", views.NoteDeleteView.as_view(), name="note-delete"),
    path("topics/", views.TopicListView.as_view(), name="topic-list"),
    path("topics/add/", views.TopicCreateView.as_view(), name="topic-add"),
    path("topics/<slug:slug>/", views.TopicDetailView.as_view(), name="topic-detail"),
    path("topics/<slug:slug>/edit/", views.TopicUpdateView.as_view(), name="topic-edit"),
    path("topics/<slug:slug>/delete/", views.TopicDeleteView.as_view(), name="topic-delete"),
]
