from django.db import models

# Create your models here.
class User(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField(unique=True)
    password = models.CharField(max_length=200)
    phone=models.IntegerField()
    languages = models.CharField(max_length=200)
    address = models.TextField()
    profilepic=models.FileField(upload_to='profile/',blank=True,null=True)

class Feedback(models.Model):
   RATING_CHOICES = [
      (1, '1'),
      (2, '2'),
      (3, '3'),
      (4, '4'),
      (5, '5'),
      ]
   feedback_text = models.TextField() 
   rating = models.IntegerField(choices=RATING_CHOICES) 
   created_at = models.DateTimeField(auto_now_add=True)
   email = models.EmailField()
   def str(self):
      return f"Rating: {self.rating}, feedback: {self.feedback_text[:50]}..."


# musicapp/models.py
from django.db import models

class Song(models.Model):
    name = models.CharField(max_length=255)  # Song title
    mood = models.CharField(max_length=50)
    language = models.CharField(max_length=200,blank=True,null=True)
    audio_file = models.FileField(upload_to='songs/')  # Path to the audio file

    def __str__(self):
        return f"{self.name} ({self.mood})"