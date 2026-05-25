from core.models import Expense,Group,GroupMember,category,User
from rest_framework import status
from core.api.serializers import GroupSerializer,BasicUserSerializer,GroupMemberSerializer
from rest_framework.response import Response
from rest_framework.views import APIView


class UserView(APIView):
    
    def get(self,request):
        pass

class GroupListView(APIView):

    def get(self,request):
        #list of all the groups user is member of 

        user=request.user
        groups=Group.objects.filter(members__user=user,members__is_active=True)
        serializer=GroupSerializer(groups,many=True)
        return Response(serializer.data)
        


'''I've created a serializer instance/object of the GroupSerializer class, and 
I've passed in data, request.data. Then I see if that serializer object is valid, 
which means I am checking that the email field has an email and the character field
 has a character. When all these things are checked and its valid , then we create the 
 group, and at the createdby field we insert the user's name, and we want that the user 
 who is creating the group should automatically be the member of the group, so we do
GroupMember. objects. Create to create the group member. After that, we return a response. '''

''' class GroupCreateView(APIView):

    def post(self,request):

        user = request.user

        serializer=Groupserializer(data=request.data)

        if serializer.is_valid():
            group= Group.objects.create(
                created_by=user,
                **serializer.validated_data
            )

            GroupMember.objects.create(
                group=group,
                user=user,
            )
            return Response(GroupSerializer(group).data,status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)
'''
# 2nd iterration moving creation and validation into serializer  from my view 

class GroupCreateView(APIView):

    def post(self,request):

        serializer=GroupSerializer(data=request.data,context={'request':request})

        if serializer.is_valid():
            group=serializer.save()
            return Response(GroupSerializer(group).data,status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)


class GroupDetailsView(APIView):

    def get(self,request,group_id):

        try:
            group=Group.objects.get(id=group_id)
        except Group.DoesNotExist:
            return Response("Group not found",status=status.HTTP_404_NOT_FOUND)
        
        if not group.members.filter(user=request.user).exists():
            return Response("You are not a member of this group",status=status.HTTP_403_FORBIDDEN)
        serializer=GroupSerializer(group)
        return Response(serializer.data)
