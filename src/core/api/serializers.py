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

        def create(self,validated_data):

            request=self

            pass

        read_only_fields=['created_by','created_at']


        

