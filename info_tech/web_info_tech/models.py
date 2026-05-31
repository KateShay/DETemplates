from django.db import models

class Genre(models.Model):
    name = models.CharField()

    def __str__(self):
        return self.name

class Book(models.Model):
    title = models.CharField()
    author = models.CharField()
    genre = models.ForeignKey(Genre, on_delete=models.CASCADE)
    isbn = models.CharField()

    def __str__(self):
        return self.title