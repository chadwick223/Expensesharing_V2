from django.contrib import admin
from .models import User,Group,GroupMember,Expense,category
# Register your models here.
admin.site.register(User)
admin.site.register(Group)
admin.site.register(GroupMember)
admin.site.register(Expense)
admin.site.register(category)
