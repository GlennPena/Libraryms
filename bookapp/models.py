from django.db import models
from django.core.exceptions import ValidationError

class BookRecord(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    isbn = models.CharField(max_length=13, unique=True)
    published_date = models.DateField()
    genre = models.CharField(max_length=100)
    date_added = models.DateTimeField(auto_now_add=True)

    def clean(self):
        if not self.isbn.isdigit():
            raise ValidationError("ISBN must contain only numbers.")

    def __str__(self):
        return f"{self.title} by {self.author}"
