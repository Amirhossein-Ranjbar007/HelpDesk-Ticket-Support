from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from .models import User
from .serializers import (RgeisterationSerializer,VerifyRegisteratonSerializer,OtpLoginSerializer,
    OtpLoginVerifySerializer, ForgotPasswordSerializer, VerifyForgotPasswordSerilizer,
    ResetPasswordSerializer, LogoutSerializer, ProfileSerializer)
from rest_framework.permissions import IsAuthenticated, AllowAny
from django.core.cache import cache
from services.utils import send_sms, verify_otp
from django.contrib.auth.hashers import make_password
import secrets
from django.contrib.auth.password_validation import validate_password
from services.jwt import get_tokens_for_user
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.exceptions import TokenError
from rest_framework.generics import RetrieveAPIView, UpdateAPIView
from .throttlers import ProfileViewThrottle,UpdateProfileThrottle,ChangePasswordThrottle
from rest_framework.throttling import AnonRateThrottle,UserRateThrottle


class RegisterView(APIView):

    def post(self, request):

        serializer = RgeisterationSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)


        data = serializer.validated_data

        cache.set(f"register_{data['phone']}", {'phone': data['phone'],
                        'username': data['username'],
                        'password': make_password(data['password'])
                    },
                    timeout=300
        
        
        )

        send_sms(data['phone'])

        return Response({'message': 'OTP sent successsfully!'}, status=status.HTTP_200_OK)




class VerifyRegisterView(APIView):

    def post(self, request):

        serializer = VerifyRegisteratonSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        data = serializer.validated_data
        registered_data = cache.get(f"register_{data['phone']}")

        if not registered_data:
            return Response({'error': 'Registeration expired!'}, status=status.HTTP_404_NOT_FOUND)

        if not verify_otp(registered_data['phone'], data['otp_code']):
            return Response({'error': 'Invalid or expired OTP!'}, status=status.HTTP_404_NOT_FOUND)

        User.objects.create(phone=registered_data['phone'],
                            username=registered_data['username'],
                            password=registered_data['password']
                            )

        cache.delete(f'register_{data["phone"]}')

        return Response({'message': 'User created successfully!'}, status=status.HTTP_201_CREATED)




class LoginView(APIView):

    permission_classes=[AllowAny]
    throttle_classes = [UserRateThrottle,AnonRateThrottle]

    def post(self, request):

        serializer = OtpLoginSerializer(data=request.data, context={'request':request})
        serializer.is_valid(raise_exception=True)

        user = serializer.validated_data
        challenge_id = secrets.token_urlsafe(32)
        cache.set(f"login:{challenge_id}", {'phone': user.phone}, timeout=180)

        send_sms(user.phone)

        return Response({'message': 'OTP sent successfully!', 'challenge_id': challenge_id}, status=status.HTTP_200_OK)
    

class VerifyLoginView(APIView):

    permission_classes=[AllowAny]
    throttle_classes = [UserRateThrottle,AnonRateThrottle]
    
    def post(self, request):

        serializer = OtpLoginVerifySerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        
        data = serializer.validated_data
        phone = cache.get(f"login:{data['challenge_id']}")

        if not verify_otp(phone, data['otp_code']):
            return Response({'error':'Invalide or expired OTP!'}, status=status.HTTP_404_NOT_FOUND)

        user = User.objects.filter(phone=data['phone'])

        token = get_tokens_for_user(user)

        return Response({'message': 'user logged in successfully!', 'token': token}, status=status.HTTP_200_OK)



class ForgotPasswordView(APIView):

    throttle_classes = [ChangePasswordThrottle]

    def post(self, request):

        serializer = ForgotPasswordSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        user = serializer.validated_data
        challenge_id = secrets.token_urlsafe(32)
        cache.set(f"forgot_password:{challenge_id}", {'phone': user.phone}, timeout=300)
        
        send_sms(user.phone)
        
        return Response({'message': 'OTP sent successfully!', 'challenge_id': challenge_id}, status=status.HTTP_200_OK)



class VerifyForgotPasswordView(APIView):

    throttle_classes = [ChangePasswordThrottle]

    def post(self, request):

        serializer = VerifyForgotPasswordSerilizer(data=request.data)
        serializer.is_valid(raise_exception=True)

        data = serializer.validated_data
        phone = cache.get(f"forgot_password:{data['challenge_id']}")
        
        if not verify_otp(phone, data['otp_code']):
            return Response({'error':'Invalide or expired OTP!'}, status=status.HTTP_404_NOT_FOUND)
        
        
class ResetPasswordView(APIView):

    throttle_classes = [ChangePasswordThrottle]

    def post(self, request):

        serializer = ResetPasswordSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        data= serializer.validated_data
        challenge = cache.get(f"forgot_password:{data['challenge_id']}")

        if challenge is None:
            return Response({"error": 'challenge expired or invalide'}, status=status.HTTP_404_NOT_FOUND)

        user = User.objects.filter(phone=challenge['phone']).first()
        if user is None:
            return Response({'error': 'user not password!'}, status=status.HTTP_404_NOT_FOUND)

        validate_password(data['new_password'], user=user)
        user.set_password(data['new_password'])
        user.save(update_fields=['password'])

        cache.delete(f"forgot_password:{data['challenge_id']}")                
        return Response({'message': 'password changed successfully!'}, status=status.HTTP_404_NOT_FOUND)




class LogoutView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):

        serializer = LogoutSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        data = serializer._validated_data

        try:
            refresh_token = RefreshToken(data['refresh_token'])
            refresh_token.blacklist()

            return Response({'message': 'user logged out successfully!'}, status=status.HTTP_200_OK)

        except TokenError:
            return Response({"error": 'Invalid or expired token!'}, status=status.HTTP_404_NOT_FOUND)


class ProfileView(RetrieveAPIView):

    permission_classes=[IsAuthenticated]
    throttle_classes = [ProfileViewThrottle]
    serializer_class = ProfileSerializer
    
    def get_object(self):
        return self.request.user

    def retrieve(self, request, *args, **kwargs):
        user = self.get_object()

        cache_key = f'profile:{user.id}'

        cache_data = cache.get(cache_key)
        if cache_data is not None:
            return Response(cache_data)

        serializer = self.get_serializer(user)
        data = serializer.data
        cache.set(cache_key, data, timeout=300)

        return Response(data)


class ProfileUpdateView(UpdateAPIView):

    permission_classes = [IsAuthenticated]
    throttle_classes = [UpdateProfileThrottle]
    serializer_class = [ProfileSerializer]

    def get_object(self):
        return self.request.user

    def perform_update(self, serializer):
        serializer.save()
        user = self.get_object()

        cache.delete(f'profile:{user.id}')  







