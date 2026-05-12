from django.db import models
from django.contrib.auth.models import AbstractUser
from .manager import UserManager

# Create your models here.
class User(AbstractUser):
    username = None # Remove the username field inherited from AbstractUser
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

    objects = UserManager()

    def __str__(self):

        return f"{self.name} ({self.email})"

class Group(models.Model):
    name=models.CharField(max_length=255,unique=True,null=False,blank=False)
    description=models.TextField(null=True,blank=True)
    created_by=models.ForeignKey(User,on_delete=models.CASCADE,related_name='groups_created')
    created_at=models.DateTimeField(auto_now_add=True)


    def __str__(self):
        return self.name
    
class GroupMember(models.Model):
    group=models.ForeignKey(Group,on_delete=models.CASCADE,related_name='members')
    user=models.ForeignKey(User,on_delete=models.CASCADE,related_name='expense_groups')

    joined_at=models.DateTimeField(auto_now_add=True)
    is_active=models.BooleanField(default=True)



    def __str__(self):
        return f'{self.user.email} in {self.group.name}'
    

    class Meta:

        constraints=[
            models.UniqueConstraint(fields=["group","user"],name="unique_group_member")
        ]


class Expense(models.Model):

    class SplitType(models.TextChoices):
        EQUAL='EQUAL','Equal'
        PERCENTAGE='PERCENTAGE','Percentage'
        EXACT='EXACT','Exact'

    group=models.ForeignKey(Group,on_delete=models.CASCADE,related_name='expenses')
    description=models.CharField(max_length=1000)
    amount=models.DecimalField(max_digits=10,decimal_places=2)
    paid_by=models.ForeignKey(User,on_delete=models.CASCADE,related_name='expenses_paid')
    created_at=models.DateTimeField(auto_now_add=True)
    split_type=models.CharField(max_length=20,choices=SplitType.choices,default=SplitType.EQUAL)
    deleted_at = models.DateTimeField(null=True, blank=True)
    category=models.ForeignKey('category',on_delete=models.SET_NULL,null=True,blank=True)

    class Meta:
        indexes=[
            models.Index(fields=["group","-created_at"]),
            models.Index(fields=["paid_by","-created_at"]),
        ]
    def __str__(self):
        return f"{self.description} - {self.amount} paid by {self.paid_by}"


class category(models.Model):

    name=models.CharField(max_length=100,unique=True,blank=False,null=False)
    icon=models.CharField(max_length=50,blank=True)
    color=models.CharField(max_length=20,blank=True)

    class Meta:
        verbose_name_plural = "Categories"

    def __str__(self):

        return self.name