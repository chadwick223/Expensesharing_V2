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
        

    


