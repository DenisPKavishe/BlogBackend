from django.db import models

# Create your models here.
class Post(models.Model):
    title = models.CharField(max_length=100)
    description= models.TextField()
    date= models.DateField(auto_now_add=True)
    image=models.ImageField(upload_to='images/')

    def __str__(self):
        return self.title