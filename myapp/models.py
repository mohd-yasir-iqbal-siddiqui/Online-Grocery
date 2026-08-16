from django.db import models

# Create your models here.
class contact_tbl(models.Model):
    name=models.CharField(max_length=100)
    email=models.CharField(max_length=100)
    subject=models.CharField(max_length=100)
    message=models.CharField(max_length=100)
    def __str__(self):
        return f"{self.name} {self.email} {self.subject} {self.message}"

class Signup(models.Model):
    id=models.AutoField(primary_key=True)
    email=models.CharField(max_length=100)
    password=models.CharField(max_length=100)

    def __str__(self):
        return f"{self.email}"