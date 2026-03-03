from django.db import models
from django.contrib.auth.models import User

class Movie(models.Model):
    id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=255)
    price = models.IntegerField()
    description = models.TextField()
    thumbnail_url = models.URLField(blank=True, null=True)

    def __str__(self):
        return str(self.id) + ' - ' + self.name

class Review(models.Model):
    id = models.AutoField(primary_key=True)
    comment = models.CharField(max_length=255)
    date = models.DateTimeField(auto_now_add=True)
    movie = models.ForeignKey(Movie, on_delete=models.CASCADE)
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    def __str__(self):
        return str(self.id) + ' - ' + self.movie.name
    
from django.db.models.signals import post_delete
from django.dispatch import receiver

@receiver(post_delete)
def delete_file_on_model_delete(sender, instance, **kwargs):
    if hasattr(instance, 'image') and instance.image:
        instance.image.delete(save=False)

 

    

# class Comment(models.Model):
#     id = models.AutoField(primary_key=True)
#     commment = models.CharField(max_length=500)
#     date = models.DateTimeField(auto_now_add=True)