# Use this file for your API viewsets only
# E.g., from rest_framework import ...
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated, AllowAny
from rest_framework.exceptions import PermissionDenied
from .models import Album, Song, AlbumTracklistItem, User
from .serializers import AlbumSerializer, SongSerializer, AlbumTracklistItemSerializer, UserSerializer

# Album API ViewSet
class AlbumViewSet(viewsets.ModelViewSet):
    queryset = Album.objects.all()
    serializer_class = AlbumSerializer
    permission_classes = [AllowAny]

    def perform_create(self, serializer):
        user = self.request.user
        if user.musicmanageruser.role != 'editor':
            raise PermissionDenied("Only editors can create albums.")
        serializer.save()

    def perform_destroy(self, instance):
        user = self.request.user
        if user.musicmanageruser.role != 'editor':
            raise PermissionDenied("Only editors can delete albums.")
        instance.delete()

# Song API ViewSet
class SongViewSet(viewsets.ModelViewSet):
    queryset = Song.objects.all()
    serializer_class = SongSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        user = self.request.user
        if not hasattr(user, 'musicmanageruser') or user.musicmanageruser is None:
            print(f"User {user.username} does not have an associated MusicManagerUser.")
            raise PermissionDenied("User does not have a music manager.")
        if user.musicmanageruser.role != 'editor':
            print(f"User {user.username} does not have permission. Role: {user.musicmanageruser.role}")
            raise PermissionDenied("Only editors can create songs.")
        serializer.save()


    def perform_destroy(self, instance):
        user = self.request.user
        # Check if the user has a musicmanageruser and if the role is 'editor'
        if not hasattr(user, 'musicmanageruser') or user.musicmanageruser is None:
            raise PermissionDenied("User does not have a music manager.")
        if user.musicmanageruser.role != 'editor':
            raise PermissionDenied("Only editors can delete songs.")
        instance.delete()


# Tracklist API ViewSet
class AlbumTracklistViewSet(viewsets.ModelViewSet):
    queryset = AlbumTracklistItem.objects.all()
    serializer_class = AlbumTracklistItemSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        user = self.request.user
        if user.musicmanageruser.role not in ['artist', 'editor']:
            raise PermissionDenied("You do not have permission to modify the tracklist.")
        serializer.save()

class UserViewSet(viewsets.ModelViewSet):
    queryset=User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]