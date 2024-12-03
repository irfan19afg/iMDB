# Write your serialisers here
from rest_framework import serializers
from .models import Album, Song, User, MusicManagerUser, AlbumTracklistItem
from django.db.models import Sum

class SongSerializer(serializers.ModelSerializer):
    class Meta:
        model = Song
        fields = ['id', 'title', 'running_time']

# Serializer for the AlbumTracklistItem through model
class AlbumTracklistItemSerializer(serializers.ModelSerializer):
    song_name = serializers.ReadOnlyField(source='song.title')
    album_title = serializers.ReadOnlyField(source='album.title')
    
    class Meta:
        model = AlbumTracklistItem
        fields = ['id' ,'song', 'song_name', 'album', 'album_title', 'position']

# Serializer for the Album model
class AlbumSerializer(serializers.ModelSerializer):
    short_description = serializers.SerializerMethodField()
    release_year = serializers.SerializerMethodField()
    total_playtime = serializers.SerializerMethodField()
    songs = AlbumTracklistItemSerializer(many=True, source='tracklist', read_only=True)

    class Meta:
        model = Album
        fields = ['id', 'title', 'description', 'artist', 'price',
                   'format', 'release_date', 'cover_image', 'slug',
                     'short_description',
                       'total_playtime', 'release_year','songs'
                     ]
        read_only_fields = ['slug']

    def get_release_year(self, obj):
        return obj.release_date.year
    
    def get_total_playtime(self, obj):
        total_playtime = obj.tracklist.aggregate(Sum('song__running_time'))['song__running_time__sum']
        return total_playtime if total_playtime else 0
    
    def get_short_description(self, obj):
        if obj.description:
            return obj.description[:255] + '_' if len(obj.description) > 255 else obj.description
        return ''

# Serializer for the User model
class UserSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ['id', 'username', 'password']
        extra_kwargs = {'password': {'write_only': True}} 

    def create(self, validated_data):
        user = User.objects.create_user(**validated_data)
        return user

# Serializer for the MusicManagerUser model
class MusicManagerUserSerializer(serializers.ModelSerializer):
    user = UserSerializer() 

    class Meta:
        model = MusicManagerUser
        fields = ['user', 'role', 'display_name']
