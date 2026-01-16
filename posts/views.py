from django.views.generic import (
    ListView,
    DetailView,
    CreateView,
    UpdateView,
    DeleteView
)
from .models import Post
from django.urls import reverse_lazy

# List view
class PostListView(ListView):
    model = Post
    template_name = "posts/list.html"

# Detail view
class PostDetailView(DetailView):
    model = Post
    template_name = "posts/detail.html"
    context_object_name = "single_post"

# Create view
class PostCreateView(CreateView):
    model = Post
    template_name = "posts/new.html"
    fields = ["title", "body"]  # removed subtitle

    # Redirect to detail page after creation
    def get_success_url(self):
        return reverse_lazy("post_detail", kwargs={"pk": self.object.pk})

# Update view (Mini Challenge 5)
class PostUpdateView(UpdateView):
    model = Post
    template_name = "posts/edit.html"
    fields = ["title", "body"]  # removed subtitle

    # Redirect back to the detail page after update
    def get_success_url(self):
        return reverse_lazy("post_detail", kwargs={"pk": self.object.pk})

# Delete view
class PostDeleteView(DeleteView):
    model = Post
    template_name = "posts/delete.html"
    success_url = reverse_lazy("post_list")



