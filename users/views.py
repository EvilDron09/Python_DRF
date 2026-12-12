from django.db.migrations import serializer
from rest_framework.response import Response
from rest_framework.views import APIView
from django.forms import model_to_dict

import users
from users.models import UserModel
from rest_framework import status

from users.serializers import UserSerializer


class UserListCreateView(APIView):
    def get (self,*args, **kwargs):
        users = UserModel.object.all()
        serializer = UserSerializer(instance=users, many=True)
        return Response(serializer.data, status.HTTP_200_OK)

    def post(self, *args, **kwargs):
        data = self.request.data

        serializer = UserSerializer(data=data)

        # if not serializer.is_valid():
        #     return Response(serializer.errors, status.HTTP_400_BAD_REQUEST)

        serializer.is_valid(raise_exception=True)
        serializer.save()
        # user = UserModel(
        #     name = data['name'],
        #     age = data['age'],
        #     status = data['status'],
        #     weight = data['weight'],
        # )
        # user.save()
        # response = {'name':user.name, 'age':user.age, 'status':user.status, 'weight':user.weight}
        # user = UserModel.object.create(**serializer.data)
        # response = model_to_dict(user)
        return Response(serializer.data, status.HTTP_201_CREATED)
class UserRetrieveUpdateDestroyView(APIView):

    def get(self, *args, **kwargs):
        pk=kwargs['pk']
        try:
            user = UserModel.object.get(pk=pk)
        except UserModel.UserModel.DoesNotExist:
            return Response(f'User {pk} does not exist')
        serializer = UserSerializer(user)
        return Response(serializer.data, status.HTTP_200_OK)

    def put(self, *args, **kwargs):
        pk = kwargs['pk']
        try:
            user = UserModel.object.get(pk=pk)
        except UserModel.UserModel.DoesNotExist:
            return Response(f'User {pk} does not exist')
        data = self.request.data
        serializer = UserSerializer(instance=user, data=data)
        serializer.is_valid(raise_exception=True)
        serializer.save()
        # for k,v in  data.items():
        #     setattr(user, k,v)
        # user.save()
        return Response(serializer.data, status.HTTP_200_OK)

    def delete(self, *args, **kwargs):
        pk = kwargs['pk']
        try:
            UserModel.object.get(pk=pk).delete()
        except UserModel.UserModel.DoesNotExist:
            return Response(f'User {pk} does not exist')
        return Response(status.HTTP_204_NO_CONTENT)
