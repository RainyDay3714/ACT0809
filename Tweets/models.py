from operator import truediv

from django.db import models

class Tweet(models.Model):
    content = models.CharField(max_length = 200)
    image = models.ImageField(upload_to = 'tweet_images/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

def __str__(self):
    return f"Tweet by {self.id}: {self.content[:20]}..."

