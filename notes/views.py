from django.urls import reverse_lazy
from django.views.generic import ListView, DetailView
from django.views.generic.edit import CreateView, UpdateView, DeleteView
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.contrib.auth.forms import UserCreationForm

from .models import Note, Topic


class NoteListView(ListView):
    model = Note


class NoteCreateView(LoginRequiredMixin, CreateView):
    model = Note
    fields = ["title", "content"]
    success_url = reverse_lazy("note-list")

    def form_valid(self, form):
        form.instance.created_by = self.request.user
        return super().form_valid(form)


class NoteUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Note
    fields = ["title", "content"]
    success_url = reverse_lazy("note-list")

    def test_func(self):
        return self.get_object().created_by == self.request.user


class NoteDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Note
    success_url = reverse_lazy("note-list")

    def test_func(self):
        note = self.get_object()
        user = self.request.user
        return user.is_superuser or note.created_by == user


class SignUpView(CreateView):
    form_class = UserCreationForm
    template_name = "registration/signup.html"
    success_url = reverse_lazy("login")


class TopicListView(ListView):
    model = Topic
    context_object_name = "topics"


class TopicDetailView(DetailView):
    model = Topic


class TopicCreateView(LoginRequiredMixin, CreateView):
    model = Topic
    fields = ["title", "description", "parent", "public"]
    success_url = reverse_lazy("topic-list")


class TopicUpdateView(LoginRequiredMixin, UpdateView):
    model = Topic
    fields = ["title", "description", "parent", "public"]
    success_url = reverse_lazy("topic-list")


class TopicDeleteView(LoginRequiredMixin, DeleteView):
    model = Topic
    success_url = reverse_lazy("topic-list")
