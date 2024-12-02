from .models import Album, MusicManagerUser
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse, reverse_lazy
from django.contrib.auth.views import LoginView
from django.contrib.auth.views import LogoutView
from django.core.exceptions import PermissionDenied

class AlbumListView(ListView):
    model = Album
    template_name = 'label_music_manager/album/album.html'
    context_object_name = 'albums'

class AlbumDetailView(DetailView):
    model = Album
    template_name = 'label_music_manager/album/detail.html'
    context_object_name = 'album'

# Create View: Create a new BOP entry
class AlbumCreateView(CreateView):
    model = Album
    template_name = 'label_music_manager/album/new.html'  
    fields = ['title', 'description', 'artist', 'price',
                   'format', 'release_date', 'cover_image', 'slug',
                     'songs'] 
    
    def dispatch(self, request, *args, **kwargs):
        if not hasattr(request.user, 'musicmanageruser') or request.user.musicmanageruser.role != 'editor':
            raise PermissionDenied("Only editors can create albums.")
        return super().dispatch(request, *args, **kwargs)

    success_url = reverse_lazy('album')
# Update View: Update an existing BOP entry
class AlbumUpdateView(UpdateView):
    model = Album
    template_name = 'label_music_manager/album/edit.html'
    fields = ['title', 'description', 'artist', 'price',
                   'format', 'release_date', 'cover_image', 'slug',
                     'songs']
    
    def get_success_url(self):
        return reverse('details', kwargs={'pk': self.object.pk}) 
    
    def dispatch(self, request, *args, **kwargs):
        if not hasattr(request.user, 'musicmanageruser') or (
            request.user.musicmanageruser.role not in ['editor', 'artist']
        ):
            raise PermissionDenied("Only editors and artists can edit albums.")
        return super().dispatch(request, *args, **kwargs)

# Delete View: Delete an existing BOP entry
class AlbumDeleteView(DeleteView):
    model = Album
    template_name = 'label_music_manager/album/delete.html'
    success_url = reverse_lazy('album') 
    def dispatch(self, request, *args, **kwargs):
        if not hasattr(request.user, 'musicmanageruser') or request.user.musicmanageruser.role != 'editor':
            raise PermissionDenied("Only editors can delete albums.")
        return super().dispatch(request, *args, **kwargs)

class UserLoginView(LoginView):
    template_name = 'registration/login.html'
    redirect_authenticated_user = True 
    success_url = reverse_lazy('album')

class UserLogoutView(LogoutView):
    template_name = 'registration/logout.html'
    next_page = reverse_lazy('login')

class HomeListView(ListView):
    model = Album
    template_name = 'label_music_manager/album/home.html'
    context_object_name = 'albums'