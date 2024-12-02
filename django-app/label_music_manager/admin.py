from django.contrib import admin
from .models import Album, Song, MusicManagerUser, AlbumTracklistItem
from django.utils.text import slugify

# Define custom admin classes if needed

class AlbumAdmin(admin.ModelAdmin):
    list_display = ['title', 'artist', 'price']
    search_fields = ('title', 'artist')
    ordering = ('id',)

class SongAdmin(admin.ModelAdmin):
    list_display = ('title', 'running_time')
    search_fields = ('title',)
    ordering = ('id',)

class MusicManagerUserAdmin(admin.ModelAdmin):
    list_display = ('user', 'role', 'display_name')
    search_fields = ('user__username', 'role')

class AlbumTracklistItemAdmin(admin.ModelAdmin):
    list_display = ['album', 'song', 'position']
    search_fields = ('album',) 

# Register the models with the admin site
admin.site.register(Album, AlbumAdmin)
admin.site.register(Song, SongAdmin)
admin.site.register(MusicManagerUser, MusicManagerUserAdmin)
admin.site.register(AlbumTracklistItem, AlbumTracklistItemAdmin)

