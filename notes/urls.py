from django.urls import path
from . import views

urlpatterns = [
    path("", views.NoteListView.as_view(), name="note-list"),
    path("signup/", views.SignUpView.as_view(), name="signup"),
    path("notes/add/", views.NoteCreateView.as_view(), name="note-add"),
    path("notes/<int:pk>/edit/", views.NoteUpdateView.as_view(), name="note-edit"),
    path("notes/<int:pk>/delete/", views.NoteDeleteView.as_view(), name="note-delete"),
]
