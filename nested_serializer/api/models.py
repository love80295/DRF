from django.db import models

# Create your models here.

class Singer(models.Model):
    name = models.CharField(max_length=100)
    gender = models.CharField(max_length=20)

    def __str__(self):
        return self.name

# now we have to define the reltion between these two models
# like many to one -> singer => multiple songs

class Song(models.Model) :
    title = models.CharField(max_length=345)
    singer = models.ForeignKey(Singer , on_delete=models.CASCADE , related_name='sangedsongs')
    duration = models.IntegerField()

    def __str__(self):
        return self.title