from rest_framework import serializers
from .models import User
from django.contrib.auth import authenticate



class RgeisterationSerializer(serializers.Serializer):


    phone = serializers.CharField(max_length=11, required=True)
    username = serializers.CharField(max_length=30, required=True)
    password = serializers.CharField(required=True)
    confirmed_password = serializers.CharField(required=True)


    def validate_phone(self, value):

        """
        we can't have to account with a same phone number. so we added this validation!
        """

        if User.objects.filter(phone=value).exists():
            raise serializers.ValidationError('this phone number has already exists!')
        
        return value



    def validate(self, data):

        """
        confirmation password must be exactly as the same as password that choosed first and 
        thats why we made this validation!
        """

        if data['password'] != data['confirmed_password']:
            raise serializers.ValidationError('passwords are not match!')

        return data


class VerifyRegisteratonSerializer(serializers.Serializer):

    otp_code = serializers.CharField(max_length=6, required=True)



class OtpLoginSerializer(serializers.Serializer):

    phone = serializers.CharField(max_length=11, required=True)
    password = serializers.CharField(required=True)



    def validate_phone(self, value):

        """
        only registered users can login. thats why we added this validation!
        """

        if not User.objects.filter(phone=value).exists():
            raise serializers.ValidationError('this phone number does not exist!')



    def validate(self, attrs):
        phone = attrs.get('phone')
        password = attrs.get('password')

        user = authenticate(
            request=self.context.get('request'),
            phone=phone,
            password=password
        )
        if not user:
            raise serializers.ValidationError('Invalide phone number or password')
    



class OtpLoginVerifySerializer(serializers.Serializer):

    otp_code = serializers.CharField(max_length=6, required=True)
    challenge_id = serializers.CharField(required=True)



class ForgotPasswordSerializer(serializers.Serializer):
        
    phone = serializers.CharField(max_length=11, required=True)




class VerifyForgotPasswordSerilizer(serializers.Serializer):

    otp_code = serializers.CharField(max_length=6, required=True)
    challenge_id = serializers.CharField(required=True)




class ResetPasswordSerializer(serializers.Serializer):

    new_password = serializers.CharField(required=True)
    confirme_new_password = serializers.CharField(required=True)
    challenge_id = serializers.CharField(required=True)

    def validate(self, data):
        if data['new_password'] != data['confirme_new_password']:
            raise serializers.ValidationError('passwords are not match!')




class LogoutSerializer(serializers.Serializer):

    refresh_token = serializers.CharField()




class ProfileSerializer(serializers.ModelSerializer):

    class Meta:
        model = User
        fields = ['phone', 'username', 'email', 'first_name', 'last_name',
             'role', 'date_joined', 'updated']

        read_only_fields = ['role', 'date_joined', 'updated']