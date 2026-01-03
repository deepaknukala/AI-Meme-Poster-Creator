from django.db import models

class Meme(models.Model):
    image = models.ImageField(upload_to='memes/')
    top_text = models.CharField(max_length=200)
    bottom_text = models.CharField(max_length=200)

    def __str__(self):
        return self.top_text
