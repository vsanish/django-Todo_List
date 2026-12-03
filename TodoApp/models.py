from django.db import models

# Create your models here.

class USERS(models.Model):
    NAME=models.CharField(max_length=25,unique=True)
    PASSWORD=models.CharField(max_length=20)
    CONFIRMPASSWORD=models.CharField(max_length=20)


class TASK(models.Model):
    USER=models.ForeignKey(USERS,on_delete=models.CASCADE)
    TITLE=models.CharField(max_length=100)
    DESCRIPTION=models.TextField()
    COMPLETE=models.BooleanField(default=False)


