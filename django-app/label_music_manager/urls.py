# Use this file to specify your subapp's routes
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .api_views import AlbumViewSet, SongViewSet, AlbumTracklistViewSet, UserViewSet
from .views import AlbumCreateView,AlbumDeleteView,AlbumUpdateView, UserLoginView, UserLogoutView, AlbumListView, AlbumDetailView, HomeListView

# Initialize the router and register viewsets with it
router = DefaultRouter()
router.register('albums', AlbumViewSet, basename='album')
router.register('songs', SongViewSet, basename='song') 
router.register('users', UserViewSet, basename='user') 
router.register('tracklist', AlbumTracklistViewSet, basename='tracklist')

urlpatterns = [
    path('api/', include(router.urls)),
    path('', HomeListView.as_view(), name='home'),
    path('albums/', AlbumCreateView.as_view(), name='album'),
    path('accounts/login/', UserLoginView.as_view(), name='login'),
    path('albums/<int:pk>/', AlbumDetailView.as_view(), name='details'),
    path('albums/<int:pk>/edit/', AlbumUpdateView.as_view(), name='album_edit'),
    path('albums/<int:pk>/delete/', AlbumDeleteView.as_view(), name='album_delete'),
    path('albums/<int:pk>/<slug:slug>/', AlbumDetailView.as_view(), name='album_details'),
    path('accounts/logout/', UserLogoutView.as_view(), name='logout'),
    path('albums/new/', AlbumCreateView.as_view(), name='album_create'),
]

