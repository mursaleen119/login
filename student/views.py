from django.shortcuts import render
from rest_framework.generics import CreateAPIView
from rest_framework.permissions import AllowAny
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from django.contrib.auth.models import User
from django.db import IntegrityError
from .serializers import UserSerializer 

# Create your views here.
class registeruserview(APIView):
    permission_classes = [AllowAny]
    
    def get(self, request):
        return Response({
            'message': 'Register endpoint - Create a new user account',
            'method': 'POST',
            'fields': {
                'first_name': 'string',
                'last_name': 'string',
                'email': 'string',
                'password': 'string'
            }
        })
    
    def post(self, request):
        serializer = UserSerializer(data=request.data)
        
        if serializer.is_valid():
            try:
                user = serializer.save()
                token, created = Token.objects.get_or_create(user=user)
                return Response({
                    'message': 'User registered successfully',
                    'token': token.key,
                    'user_id': user.id,
                    'email': user.email,
                    'first_name': user.first_name,
                    'last_name': user.last_name
                }, status=status.HTTP_201_CREATED)
            except IntegrityError:
                return Response({
                    'error': 'A user with this email already exists'
                }, status=status.HTTP_400_BAD_REQUEST)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    

class loginuserview(APIView):
    permission_classes = [AllowAny]
    
    def get(self, request):
        return Response({
            'message': 'Login endpoint - Authenticate existing user',
            'method': 'POST',
            'fields': {
                'email': 'string',
                'password': 'string'
            }
        })
    
    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')
        
        if not email or not password:
            return Response(
                {'error': 'Please provide both email and password'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Find user by email (since we use email as username)
        try:
            user = User.objects.get(email=email)
            user = authenticate(username=user.username, password=password)
        except User.DoesNotExist:
            user = None
        
        if user is not None:
            token, created = Token.objects.get_or_create(user=user)
            return Response({
                'token': token.key,
                'user_id': user.id,
                'email': user.email,
                'first_name': user.first_name,
                'last_name': user.last_name
            }, status=status.HTTP_200_OK)
        else:
            return Response(
                {'error': 'Invalid credentials'},
                status=status.HTTP_401_UNAUTHORIZED
            )

class getuserview(APIView):
    permission_classes = [AllowAny]  # Change to IsAuthenticated for production
    
    def get(self, request, user_id):
        # For testing with token: Add header "Authorization: Token <your_token>"
        try:
            user_data = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return Response(
                {'error': f'User({user_id}) not found'},
                status=status.HTTP_404_NOT_FOUND
            )
        serializer = UserSerializer(user_data)
        return Response(serializer.data, status=status.HTTP_200_OK)
         
class deluserview(APIView):
    permission_classes = [AllowAny]  # Change to IsAuthenticated for production
    
    def get(self, request, user_id):
        """Preview user before deleting"""
        try:
            user_data = User.objects.get(id=user_id)
            return Response({
                'message': f'User found. Send DELETE request to delete this user.',
                'user': {
                    'id': user_data.id,
                    'first_name': user_data.first_name,
                    'last_name': user_data.last_name,
                    'email': user_data.email
                }
            }, status=status.HTTP_200_OK)
        except User.DoesNotExist:
            return Response(
                {'error': f'User Id {user_id} not found.'},
                status=status.HTTP_404_NOT_FOUND
            )
    
    def delete(self, request, user_id):
        try:
            user_data = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return Response(
                {'error': f'User Id {user_id} not found.'},
                status=status.HTTP_404_NOT_FOUND
            )
        user_data.delete()
        return Response(
            {'message': f'User Id {user_id} deleted successfully.'},
            status=status.HTTP_200_OK
        )
class deactivateuserview(APIView):
    permission_classes = [AllowAny]  # Change to IsAuthenticated for production
    
    def get(self, request, user_id):
        """Preview user before deactivating"""
        try:
            user_data = User.objects.get(id=user_id)
            return Response({
                'message': f'User found. Send POST request to deactivate this user.',
                'user': {
                    'id': user_data.id,
                    'first_name': user_data.first_name,
                    'last_name': user_data.last_name,
                    'email': user_data.email,
                    'is_active': user_data.is_active
                }
            }, status=status.HTTP_200_OK)
        except User.DoesNotExist:
            return Response(
                {'error': f'User Id {user_id} not found.'},
                status=status.HTTP_404_NOT_FOUND
            )
    
    def post(self, request, user_id):
        try:
            user_data = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return Response(
                {'error': f'User Id {user_id} not found.'},
                status=status.HTTP_404_NOT_FOUND
            )
        user_data.is_active = False
        user_data.save()
        return Response(
            {'message': f'User Id {user_id} deactivated successfully.'},
            status=status.HTTP_200_OK
        )
        
class activateuserview(APIView):
    permission_classes = [AllowAny]  # Change to IsAuthenticated for production
    
    def get(self, request, user_id):
        """Preview user before activating"""
        try:
            user_data = User.objects.get(id=user_id)
            return Response({
                'message': f'User found. Send POST request to activate this user.',
                'user': {
                    'id': user_data.id,
                    'first_name': user_data.first_name,
                    'last_name': user_data.last_name,
                    'email': user_data.email,
                    'is_active': user_data.is_active
                }
            }, status=status.HTTP_200_OK)
        except User.DoesNotExist:
            return Response(
                {'error': f'User Id {user_id} not found.'},
                status=status.HTTP_404_NOT_FOUND
            )
    def post(self, request, user_id):
        try:
            user_data = User.objects.get(id=user_id)
        except User.DoesNotExist:
            return Response(
                {'error': f'User Id {user_id} not found.'},
                status=status.HTTP_404_NOT_FOUND
            )
        user_data.is_active = True
        user_data.save()
        return Response(
            {'message': f'User Id {user_id} activated successfully.'},
            status=status.HTTP_200_OK
        )
                                       
                       