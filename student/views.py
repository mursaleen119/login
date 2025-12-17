from multiprocessing import context
from django.shortcuts import render
from rest_framework.permissions import AllowAny, IsAuthenticated, IsAdminUser
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from django.contrib.auth.models import User
from django.db import IntegrityError
from .serializers import UserSerializer, userregistrationserializer, userloginserializer,usergetserializer,userdeleteserializer
from drf_yasg.utils import swagger_auto_schema
from drf_yasg import openapi   


# ============================================
# USER APIs - For Regular Users
# ============================================

class RegisterUserView(APIView):
    """User Registration - Public endpoint"""
    permission_classes = [AllowAny]

    @swagger_auto_schema(
        tags=['User APIs'],
        operation_summary="Register New User",
        operation_description="""Register a new user account.
        
        **Required Fields:**
        - first_name: User's first name
        - last_name: User's last name
        - email: Valid email address (will be used as username)
        - password: Strong password
        
        **Returns:** User details + authentication token""",
        request_body=openapi.Schema(
            type=openapi.TYPE_OBJECT,
            required=['first_name', 'last_name', 'email', 'password'],
            properties={
                'first_name': openapi.Schema(type=openapi.TYPE_STRING, description='First name'),
                'last_name': openapi.Schema(type=openapi.TYPE_STRING, description='Last name'),
                'email': openapi.Schema(type=openapi.TYPE_STRING, description='Email address'),
                'password': openapi.Schema(type=openapi.TYPE_STRING, description='Password'),
            }
        ),
        responses={
            201: openapi.Response(
                description="User registered successfully",
                examples={
                    "application/json": {
                        "message": "User registered successfully",
                        "token": "9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b",
                        "user_id": 1,
                        "email": "user@example.com",
                        "first_name": "John",
                        "last_name": "Doe"
                    }
                }
            ),
            400: "Bad Request - Invalid data or email already exists"
        }
    )
    def post(self, request):
        serializer = UserSerializer(data=request.data)
        if serializer.is_valid():
            try:
                user = serializer.save()
                token, _ = Token.objects.get_or_create(user=user)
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
                    'error': 'User with this email already exists'
                }, status=status.HTTP_400_BAD_REQUEST)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


class LoginUserView(APIView):
    """User Login - Public endpoint"""
    permission_classes = [AllowAny]

    @swagger_auto_schema(
        tags=['User APIs'],
        operation_summary="User Login",
        operation_description="""Authenticate user and get access token.
        
        **Required Fields:**
        - email: Your registered email
        - password: Your password
        
        **Returns:** Authentication token + user details
        
        **Usage:** Use the token in subsequent requests:
        `Authorization: Token <your_token>`""",
        request_body=openapi.Schema(
            type=openapi.TYPE_OBJECT,
            required=['email', 'password'],
            properties={
                'email': openapi.Schema(type=openapi.TYPE_STRING, description='Email address'),
                'password': openapi.Schema(type=openapi.TYPE_STRING, description='Password')
            }
        ),
        responses={
            200: openapi.Response(
                description="Login successful",
                examples={
                    "application/json": {
                        "token": "9944b09199c62bcf9418ad846dd0e4bbdfc6ee4b",
                        "user_id": 1,
                        "email": "user@example.com",
                        "first_name": "John",
                        "last_name": "Doe"
                    }
                }
            ),
            400: "Bad Request - Missing credentials",
            401: "Unauthorized - Invalid credentials"
        }
    )
    def post(self, request):
        email = request.data.get('email')
        password = request.data.get('password')

        if not email or not password:
            return Response({'error': 'Email & Password required'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            user_obj = User.objects.get(email=email)
        except User.DoesNotExist:
            return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)

        user = authenticate(username=user_obj.username, password=password)
        if user:
            token, _ = Token.objects.get_or_create(user=user)
            return Response({
                'token': token.key,
                'user_id': user.id,
                'email': user.email,
                'first_name': user.first_name,
                'last_name': user.last_name,
                'is_active': user.is_active
            })
        return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)


class UserProfileView(APIView):
    """Get Own Profile - Requires authentication"""
    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(
        tags=['User APIs'],
        operation_summary="Get Own Profile",
        operation_description="""Get authenticated user's profile information.
        
        **Authentication Required:** Include your token in header
        `Authorization: Token <your_token>`
        
        **Returns:** Your complete profile information based on the authenticated token""",
        responses={
            200: openapi.Response(
                description="Profile retrieved successfully",
                examples={
                    "application/json": {
                        "user": {
                            "id": 1,
                            "username": "user@example.com",
                            "email": "user@example.com",
                            "first_name": "John",
                            "last_name": "Doe",
                            "is_active": True
                        }
                    }
                }
            ),
            401: "Unauthorized - Invalid or missing token",
            404: "User not found"
        }
    )
    def get(self, request):
        # Use authenticated user from token
        user = request.user
        serializer = UserSerializer(user)
        return Response({'user': serializer.data}, status=status.HTTP_200_OK)


class UserChangePasswordView(APIView):
    """Change Own Password - Requires authentication"""
    permission_classes = [IsAuthenticated]

    @swagger_auto_schema(
        tags=['User APIs'],
        operation_summary="Change Own Password",
        operation_description="""Change your account password.
        
        **Authentication Required:** Include your token in header
        
        **Required Fields:**
        - old_password: Current password
        - new_password: New password
        
        **Security:** Old password must be correct""",
        request_body=openapi.Schema(
            type=openapi.TYPE_OBJECT,
            required=['old_password', 'new_password'],
            properties={
                'old_password': openapi.Schema(type=openapi.TYPE_STRING, description='Current password'),
                'new_password': openapi.Schema(type=openapi.TYPE_STRING, description='New password'),
            }
        ),
        responses={
            200: openapi.Response(
                description="Password changed successfully",
                examples={
                    "application/json": {
                        "message": "Password changed successfully",
                        "new_token": "new_token_here"
                    }
                }
            ),
            400: "Bad Request - Invalid old password",
            401: "Unauthorized"
        }
    )
    def post(self, request):
        # Use authenticated user from token
        user = request.user
        old_password = request.data.get('old_password')
        new_password = request.data.get('new_password')

        if not all([old_password, new_password]):
            return Response({'error': 'Both old and new password required'}, status=status.HTTP_400_BAD_REQUEST)

        if not user.check_password(old_password):
            return Response({'error': 'Incorrect old password'}, status=status.HTTP_400_BAD_REQUEST)
        
        user.set_password(new_password)
        user.save()
        
        # Update token
        Token.objects.filter(user=user).delete()
        token = Token.objects.create(user=user)
        
        return Response({
            'message': 'Password changed successfully',
            'new_token': token.key
        }, status=status.HTTP_200_OK)


class UserResetPasswordView(APIView):
    """Reset Password (Forgot Password) - Public endpoint"""
    permission_classes = [AllowAny]

    @swagger_auto_schema(
        tags=['Reset Password by User'],
        operation_summary="Reset Password (Forgot Password)",
        operation_description="""Reset password when user forgot it.
        
        **Public Endpoint:** No authentication required
        
        **Required Fields:**
        - email: Your registered email
        - new_password: New password you want to set
        
        **Note:** In production, this would send a reset link to email.
        For demo purposes, it directly resets the password.""",
        request_body=openapi.Schema(
            type=openapi.TYPE_OBJECT,
            required=['email', 'new_password'],
            properties={
                'email': openapi.Schema(type=openapi.TYPE_STRING, description='Registered email'),
                'new_password': openapi.Schema(type=openapi.TYPE_STRING, description='New password'),
            }
        ),
        responses={
            200: openapi.Response(
                description="Password reset successfully",
                examples={
                    "application/json": {
                        "message": "Password reset successfully. Please login with new password."
                    }
                }
            ),
            404: "User not found with this email"
        }
    )
    def post(self, request):
        email = request.data.get('email')
        new_password = request.data.get('new_password')

        if not email or not new_password:
            return Response({'error': 'Email and new password required'}, status=status.HTTP_400_BAD_REQUEST)

        try:
            user = User.objects.get(email=email)
            user.set_password(new_password)
            user.save()
            
            # Invalidate old token
            Token.objects.filter(user=user).delete()
            
            return Response({
                'message': 'Password reset successfully. Please login with new password.'
            }, status=status.HTTP_200_OK)
        except User.DoesNotExist:
            return Response({'error': 'No user found with this email'}, status=status.HTTP_404_NOT_FOUND)


# ADMIN APIs - For Administrators Only


class AdminListUsersView(APIView):
    """List All Users - Admin only"""
    permission_classes = [IsAdminUser]

    @swagger_auto_schema(
        tags=['Admin APIs'],
        operation_summary="Admin: List All Users",
        operation_description="""Get complete list of all users in the system.
        
        **Admin Only:** Requires administrator privileges.
        
        **Returns:** Array of all users with complete details""",
        responses={
            200: openapi.Response(
                description="Users list retrieved successfully",
                examples={
                    "application/json": {
                        "count": 10,
                        "users": [
                            {
                                "id": 1,
                                "username": "user@example.com",
                                "email": "user@example.com",
                                "first_name": "John",
                                "last_name": "Doe",
                                "is_active": True,
                                "is_staff": False,
                                "is_superuser": False,
                                "date_joined": "2025-12-11T10:00:00Z"
                            }
                        ]
                    }
                }
            ),
            403: "Forbidden - Admin access required"
        }
    )
    def get(self, request):
        users = User.objects.all().order_by('-id')
        users_data = []
        
        for user in users:
            users_data.append({
                'id': user.id,
                'username': user.username,
                'email': user.email,
                'first_name': user.first_name,
                'last_name': user.last_name,
                'is_active': user.is_active,
                'is_staff': user.is_staff,
                'is_superuser': user.is_superuser,
                'date_joined': user.date_joined,
                'last_login': user.last_login
            })
        
        return Response({
            'count': len(users_data),
            'users': users_data
        }, status=status.HTTP_200_OK)


class AdminUserDetailView(APIView):
    """View User Details - Admin only"""
    permission_classes = [IsAdminUser]

    @swagger_auto_schema(
        tags=['Admin APIs'],
        operation_summary="Admin: Get User Details",
        operation_description="""Get detailed information about a specific user.
        
        **Admin Only:** Requires administrator privileges.
        
        **Path Parameter:**
        - user_id: ID of the user to view""",
        responses={
            200: openapi.Response(
                description="User details retrieved",
                examples={
                    "application/json": {
                        "user": {
                            "id": 1,
                            "username": "user@example.com",
                            "email": "user@example.com",
                            "first_name": "John",
                            "last_name": "Doe",
                            "is_active": True,
                            "is_staff": False,
                            "is_superuser": False,
                            "last_login": "2025-12-11T10:00:00Z",
                            "date_joined": "2025-12-10T10:00:00Z"
                        },
                        "has_token": True
                    }
                }
            ),
            404: "User not found"
        }
    )
    def get(self, request, user_id):
        try:
            user = User.objects.get(id=user_id)
            has_token = Token.objects.filter(user=user).exists()
            
            return Response({
                'user': {
                    'id': user.id,
                    'username': user.username,
                    'email': user.email,
                    'first_name': user.first_name,
                    'last_name': user.last_name,
                    'is_active': user.is_active,
                    'is_staff': user.is_staff,
                    'is_superuser': user.is_superuser,
                    'last_login': user.last_login,
                    'date_joined': user.date_joined
                },
                'has_token': has_token
            }, status=status.HTTP_200_OK)
        except User.DoesNotExist:
            return Response({'error': f'User {user_id} not found'}, status=status.HTTP_404_NOT_FOUND)


class AdminDeleteUserView(APIView):
    """Delete User - Admin only"""
    permission_classes = [IsAdminUser]

    @swagger_auto_schema(
        tags=['Admin APIs'],
        operation_summary="Admin: Delete User",
        operation_description="""Permanently delete a user account.
        
        **Admin Only:** Requires administrator privileges.
        
        **Warning:** This action cannot be undone!
        
        **Path Parameter:**
        - user_id: ID of the user to delete""",
        responses={
            200: openapi.Response(
                description="User deleted successfully",
                examples={
                    "application/json": {
                        "message": "User 'user@example.com' (ID: 5) deleted successfully"
                    }
                }
            ),
            404: "User not found"
        }
    )
    def delete(self, request, user_id):
        try:
            user = User.objects.get(id=user_id)
            username = user.username
            user.delete()
            return Response({
                'message': f"User '{username}' (ID: {user_id}) deleted successfully"
            }, status=status.HTTP_200_OK)
        except User.DoesNotExist:
            return Response({'error': f'User {user_id} not found'}, status=status.HTTP_404_NOT_FOUND)


class AdminActivateUserView(APIView):
    """Activate User - Admin only"""
    permission_classes = [IsAdminUser]

    @swagger_auto_schema(
        tags=['Admin APIs'],
        operation_summary="Admin: Activate User",
        operation_description="""Activate a deactivated user account.
        
        **Admin Only:** Requires administrator privileges.
        
        Sets is_active=True, allowing user to login again.""",
        responses={
            200: openapi.Response(
                description="User activated",
                examples={
                    "application/json": {
                        "message": "User 'user@example.com' activated successfully",
                        "user_id": 5,
                        "is_active": True
                    }
                }
            ),
            404: "User not found"
        }
    )
    def post(self, request, user_id):
        try:
            user = User.objects.get(id=user_id)
            user.is_active = True
            user.save()
            return Response({
                'message': f"User '{user.username}' activated successfully",
                'user_id': user.id,
                'is_active': user.is_active
            }, status=status.HTTP_200_OK)
        except User.DoesNotExist:
            return Response({'error': f'User {user_id} not found'}, status=status.HTTP_404_NOT_FOUND)


class AdminDeactivateUserView(APIView):
    """Deactivate User - Admin only"""
    permission_classes = [IsAdminUser]

    @swagger_auto_schema(
        tags=['Admin APIs'],
        operation_summary="Admin: Deactivate User",
        operation_description="""Deactivate a user account.
        
        **Admin Only:** Requires administrator privileges.
        
        Sets is_active=False, preventing user from logging in.
        Data is preserved and can be reactivated later.""",
        responses={
            200: openapi.Response(
                description="User deactivated",
                examples={
                    "application/json": {
                        "message": "User 'user@example.com' deactivated successfully",
                        "user_id": 5,
                        "is_active": False
                    }
                }
            ),
            404: "User not found"
        }
    )
    def post(self, request, user_id):
        try:
            user = User.objects.get(id=user_id)
            user.is_active = False
            user.save()
            return Response({
                'message': f"User '{user.username}' deactivated successfully",
                'user_id': user.id,
                'is_active': user.is_active
            }, status=status.HTTP_200_OK)
        except User.DoesNotExist:
            return Response({'error': f'User {user_id} not found'}, status=status.HTTP_404_NOT_FOUND)


class AdminResetUserPasswordView(APIView):
    """Reset User Password - Admin only"""
    permission_classes = [IsAdminUser]

    @swagger_auto_schema(
        tags=['Reset Password by Admin'],
        operation_summary="Admin: Reset User Password",
        operation_description="""Admin can reset any user's password.
        
        **Admin Only:** Requires administrator privileges.
        
        **Required Fields:**
        - new_password: New password to set for the user
        
        **Note:** User's authentication token will be invalidated.""",
        request_body=openapi.Schema(
            type=openapi.TYPE_OBJECT,
            required=['new_password'],
            properties={
                'new_password': openapi.Schema(type=openapi.TYPE_STRING, description='New password for the user'),
            }
        ),
        responses={
            200: openapi.Response(
                description="Password reset successfully",
                examples={
                    "application/json": {
                        "message": "Password reset successfully for user 'user@example.com'",
                        "user_id": 5
                    }
                }
            ),
            400: "Bad Request - Missing new password",
            404: "User not found"
        }
    )
    def post(self, request, user_id):
        new_password = request.data.get('new_password')
        
        if not new_password:
            return Response({'error': 'new_password is required'}, status=status.HTTP_400_BAD_REQUEST)
        
        try:
            user = User.objects.get(id=user_id)
            user.set_password(new_password)
            user.save()
            
            # Invalidate user's current token
            Token.objects.filter(user=user).delete()
            
            return Response({
                'message': f"Password reset successfully for user '{user.username}'",
                'user_id': user.id,
                'note': 'User must login again with new password'
            }, status=status.HTTP_200_OK)
        except User.DoesNotExist:
            return Response({'error': f'User {user_id} not found'}, status=status.HTTP_404_NOT_FOUND)
        
class userregistrationview(APIView):  
    class_serializer = userregistrationserializer 
    queryset = User.objects.all()
    
    
    def post(self, request, *args, **kwargs):
        serializer = self.class_serializer(data=request.data)
        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
    
      
class userloginview(APIView):  
    class_serializer = userloginserializer 
    queryset = User.objects.all()
    
    
    def post(self, request, *args, **kwargs):
        serializer = self.class_serializer(data=request.data)
        if serializer.is_valid():
            email = serializer.validated_data['email']
            password = serializer.validated_data['password']
            user = authenticate(username=email, password=password)
            if user is not None:
                token, created = Token.objects.get_or_create(user=user)
                return Response({'token': token.key}, status=status.HTTP_200_OK)
            return Response({'error': 'Invalid credentials'}, status=status.HTTP_401_UNAUTHORIZED)
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)
        
class usergetview(APIView):  
    class_serializer = usergetserializer 
    queryset = User.objects.all()
    def get(self, request, *args, **kwargs):
        users = self.queryset.all()
        serializer = self.class_serializer(users, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)
    
class userdeleteview(APIView):  
    class_serializer = userdeleteserializer 
    queryset = User.objects.all()
    def delete(self, request, user_id, *args, **kwargs):
        try:
            user = self.queryset.get(id=user_id)
            user.delete()
            return Response({'message': f'User {user_id} deleted successfully.'}, status=status.HTTP_200_OK)
        except User.DoesNotExist:
            return Response({'error': f'User {user_id} not found.'}, status=status.HTTP_404_NOT_FOUND)
        
class useractivateview(APIView):  
    class_serializer = userdeleteserializer 
    queryset = User.objects.all()
    def post(self, request, user_id, *args, **kwargs):
        try:
            user = self.queryset.get(id=user_id)
            user.is_active = True
            user.save()
            return Response({'message': f'User {user_id} activated successfully.'}, status=status.HTTP_200_OK)
        except User.DoesNotExist:
            return Response({'error': f'User {user_id} not found.'}, status=status.HTTP_404_NOT_FOUND)
        
class userdeactivateview(APIView):  
    class_serializer = userdeleteserializer 
    queryset = User.objects.all()
    def post(self, request, user_id, *args, **kwargs):
        try:
            user = self.queryset.get(id=user_id)
            user.is_active = False
            user.save()
            return Response({'message': f'User {user_id} deactivated successfully.'}, status=status.HTTP_200_OK)
        except User.DoesNotExist:
            return Response({'error': f'User {user_id} not found.'}, status=status.HTTP_404_NOT_FOUND)
                                    
        