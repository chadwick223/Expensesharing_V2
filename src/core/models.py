from django.db import models
from django.contrib.auth.models import AbstractUser
# Create your models here.
class User(AbstractUser):
    email=models.EmailField(unique=True,blank=False,null=False)
    name=models.CharField(max_length=100)
    avatar=models.ImageField(upload_to='avatars/',null=True,blank=True)
    phone_number=models.CharField(max_length=15,null=True,blank=True)
    timezone=models.CharField(max_length=100,default='Asia/Kolkata')
    language=models.CharField(max_length=10,default='en')
    default_currency=models.CharField(max_length=3,default='INR')


    email_confirmed=models.BooleanField(default=False)
    phone_confirmed=models.BooleanField(default=False)

    USERNAME_FIELD="email"
    REQUIRED_FIELDS=[]

    
