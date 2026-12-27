from django.db import  models

class SportType(models.Model):
    name = models.CharField(max_length=50, unique=True)
    is_deleted = models.BooleanField(default=False)

    def __str__(self) -> str:
        return self.name



class Court(models.Model):
    name = models.CharField(max_length=150, unique=True)
    description = models.TextField(blank=True)
