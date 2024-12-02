# Write your models here
from django.db import models
from django.utils.text import slugify
from django.core.validators import MaxValueValidator, MinValueValidator
from django.utils.translation import gettext_lazy as _
from datetime import date, timedelta
from django.contrib.auth.models import User

class Song(models.Model):
    title = models.CharField(max_length=512)
    running_time = models.PositiveIntegerField(validators=[MinValueValidator(10)])  # Duration in seconds
    
    def __str__(self):
       return f"{self.title}"

class Album(models.Model):
    class FormatChoices(models.TextChoices):
        DIGITAL_DOWNLOAD = 'DD', _('Digital Download')
        CD = 'CD', _('CD')
        VINYL = 'VL', _('Vinyl')

    title = models.CharField(max_length=512, unique=True)
    artist = models.CharField(max_length=512)
    description = models.TextField(null=True, blank=True)
    cover_image = models.ImageField(blank=True, null=True, default='no_cover.png')  # 'upload_to' handled elsewhere
    price = models.DecimalField(max_digits=5, decimal_places=2, validators=[MinValueValidator(0), MaxValueValidator(999.99)])
    format = models.CharField(max_length=2, choices=FormatChoices.choices)
    release_date = models.DateField(validators=[MaxValueValidator(date.today() + timedelta(days=365 * 3))])
    slug = models.SlugField(unique=True, blank=True)  # Auto-generated
    songs = models.ManyToManyField(Song, through='AlbumTracklistItem')

    def save(self, *args, **kwargs):
        # Auto-generate slug based on title and format
        self.slug = slugify(f"{self.title}")
        #self.slug = slugify(f"{self.title}-{self.format}")
        super().save(*args, **kwargs)

    class Meta:
        constraints = [
            models.UniqueConstraint(fields=['title', 'artist', 'format'], name='unique_album_title_artist_format')
        ]

class AlbumTracklistItem(models.Model):
    album = models.ForeignKey(Album, on_delete=models.CASCADE, related_name='tracklist')
    song = models.ForeignKey(Song, on_delete=models.CASCADE)
    position = models.PositiveIntegerField(blank=True, null=True)  # Track position in album

    def __str__(self):
        return f"{self.song.title} - {self.position}"
    
    class Meta:
        constraints = [
         models.UniqueConstraint(fields=['album', 'song'], name='unique_album_song')
        ]
        ordering = ['position']
  # Order by position if available

class MusicManagerUser(models.Model):
    USER_ROLES = [
        ('artist', 'Artist'),
        ('editor', 'Editor'),
        ('viewer', 'Viewer'),
    ]
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name='musicmanageruser')
    role = models.CharField(max_length=20, choices=[('artist', 'Artist'), ('editor', 'Editor'), ('viewer', 'Viewer')])
    display_name = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.display_name} - {self.role}"