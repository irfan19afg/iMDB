from django.test import TestCase, Client
from django.urls import reverse
from django.contrib.auth.models import User
from .models import Album, MusicManagerUser, Song

class AlbumViewTests(TestCase):

    def setUp(self):
        # Create test users
        self.editor_user = User.objects.create_user(username='editor', password='testpass')
        self.editor_role = MusicManagerUser.objects.create(user=self.editor_user, role='editor', display_name='Editor User')

        self.artist_user = User.objects.create_user(username='artist', password='testpass')
        self.artist_role = MusicManagerUser.objects.create(user=self.artist_user, role='artist', display_name='Artist User')

        self.viewer_user = User.objects.create_user(username='viewer', password='testpass')
        self.viewer_role = MusicManagerUser.objects.create(user=self.viewer_user, role='viewer', display_name='Viewer User')

        # Create test data
        self.album = Album.objects.create(
            title="Test Album",
            artist="Artist User",
            price=9.99,
            format="CD",
            release_date="2023-12-01",
        )

        self.song = Song.objects.create(title="Test Song", running_time=180)
        self.album.songs.add(self.song)

        self.client = Client()

    def test_unauthenticated_user_access(self):
        # Unauthenticated user can view album list and details
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)

        response = self.client.get(reverse('details', kwargs={'pk': self.album.pk}))
        self.assertEqual(response.status_code, 200)

        # Unauthenticated user cannot access protected views
        response = self.client.get(reverse('album_create'))
        self.assertEqual(response.status_code, 403)

    def test_viewer_access(self):
        self.client.login(username='viewer', password='testpass')

        # Viewer can view album list and details
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)

        response = self.client.get(reverse('details', kwargs={'pk': self.album.pk}))
        self.assertEqual(response.status_code, 200)

        # Viewer cannot create albums
        response = self.client.get(reverse('album_create'))
        self.assertEqual(response.status_code, 403)

        response = self.client.post(reverse('album_create'), {
            'title': "Unauthorized Album",
            'artist': self.album.artist,
            'price': 9.99,
            'format': "Digital",
            'release_date': "2024-01-01",
        })
        self.assertEqual(response.status_code, 403)

        response = self.client.post(reverse('album_edit', kwargs={'pk': self.album.pk}), {
            'title': "Updated Album",
            'artist': self.album.artist,
            'price': 11.99,
            'format': "CD",
            'release_date': "2024-01-01",
        })
        self.assertEqual(response.status_code, 403)

    def test_editor_access(self):
        self.client.login(username='editor', password='testpass')

        # Editor can create albums
        response = self.client.post(reverse('album_create'), {
            'title': "New Album",
            'artist': self.album.artist,
            'price': 9.99,
            'format': "CD",
            'release_date': "2024-01-01",
        })
        self.assertEqual(response.status_code, 200)

    def test_artist_access(self):
        self.client.login(username='artist', password='testpass')

        # Artist can view and edit their albums
        response = self.client.get(reverse('home'))
        self.assertEqual(response.status_code, 200)

        response = self.client.post(reverse('album_edit', kwargs={'pk': self.album.pk}), {
            'title': "Updated Album",
            'artist': self.album.artist,
            'price': 11.99,
            'format': "CD",
            'release_date': "2024-01-01",
        })
        self.assertEqual(response.status_code, 200) 

        # Artist cannot create or delete albums
        response = self.client.get(reverse('album_create'))
        self.assertEqual(response.status_code, 403)

        response = self.client.post(reverse('album_delete', kwargs={'pk': self.album.pk}))
        self.assertEqual(response.status_code, 403)

class AlbumModelTests(TestCase):

    def test_album_slug_generation(self):
        album = Album.objects.create(
            title="Test Album",
            artist="Test Artist",
            price=9.99,
            format="CD",
            release_date="2023-12-01",
        )
        self.assertEqual(album.slug, "test-album") 

    def test_album_constraints(self):
        Album.objects.create(
            title="Unique Album",
            artist="Unique Artist",
            price=9.99,
            format="CD",
            release_date="2023-12-01",
        )

        with self.assertRaises(Exception):
            Album.objects.create(
                title="Unique Album",
                artist="Unique Artist",
                price=9.99,
                format="CD",
                release_date="2023-12-01",
            )

class SongModelTests(TestCase):

    def test_song_creation(self):
        song = Song.objects.create(title="Test Song", running_time=180)
        self.assertEqual(str(song), "Test Song")