from rest_framework import serializers
from core.models import Expense,Group,GroupMember,category,User


class BasicUserSerializer(serializers.ModelSerializer):
    class Meta:
        model=User
        fields=['id','email','name']




class GroupMemberSerializer(serializers.ModelSerializer):
    user = BasicUserSerializer(read_only=True)

    class Meta:
        model = GroupMember
        fields = ['user', 'is_active', 'joined_at','id']



class GroupSerializer(serializers.ModelSerializer):

    created_by=BasicUserSerializer(read_only=True)
    members=GroupMemberSerializer(many=True,read_only=True)

## this is done to get users in the request and check if the user is valid
## and if the user is valid we add it to the group, I'm moving the view logic here
## to make it more clean and organized 


    def validate_name(self,value):

        if Group.objects.filter(name=value).exists():

            raise serializers.ValidationError("Group with this name already exists")
        return value

    def create(self,validated_data):
        
        request=self.context.get('request')
        user=request.user

        group=Group.objects.create(
            created_by=user,
            **validated_data
        )

        GroupMember.objects.create(
            group=group,
            user=user,
            is_active=True
        )

        return group

    class Meta:
        model=Group
        fields=[
            'id',
            'name',
            'description',
            'created_by',
            'members',
            'created_at'
        ]


        

        read_only_fields=['created_by','created_at']


        

