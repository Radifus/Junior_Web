from django.db import models

# Create your models here.
class Course(models.Model):
    title = models.CharField()
    description = models.TextField()
    image = models.ImageField()
    def __str__(self):
        return self.title


class Mentors(models.Model):
    name = models.CharField()
    description = models.TextField()
    job = models.TextField()
    image = models.ImageField()

    def __str__(self):
        return self.name


class Projects(models.Model):
    title = models.CharField()
    image = models.ImageField()

    def __str__(self):
        return self.title



class Contact(models.Model):
    title = models.CharField()
    description = models.TextField()
    image = models.ImageField()

    def __str__(self):
        return self.title