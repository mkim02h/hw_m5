from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .serializers import UserRegisterSerializer, UserAuthSerializer, UserConfirmSerializer
from django.contrib.auth.models import User
from django.contrib.auth import authenticate
from rest_framework.authtoken.models import Token
from .models import UserConfirmation, generate_confirmation_code
# Create your views here.

@api_view(['POST'])
def confirm_user_api_view(request):
    serializer = UserConfirmSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    username = serializer.validated_data.get('username')
    code = serializer.validated_data.get('code')
    try:
        confirmation = UserConfirmation.objects.select_related('user').get(user__username=username, code=code)
    except UserConfirmation.DoesNotExist:
        return Response({'error': 'Неверный username или код подтверждения'}, status=status.HTTP_400_BAD_REQUEST)
    user = confirmation.user
    user.is_active = True
    user.save()
    confirmation.delete()

    return Response({'message': 'Аккаунт подтверждён'})

@api_view(['POST'])
def authentication_api_view(request):
        serializer = UserAuthSerializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        username = serializer.validated_data.get('username')
        password = serializer.validated_data.get('password')
        user = authenticate(username=username, password=password) 
        if user:
            token, created = Token.objects.get_or_create(user=user)
            return Response(status=status.HTTP_200_OK, data={'key': token.key})
        return Response(status=status.HTTP_401_UNAUTHORIZED)

@api_view(['POST'])
def registration_api_view(request):
    serializer = UserRegisterSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)
    username = serializer.validated_data.get('username')
    password = serializer.validated_data.get('password')
    user = User.objects.create_user(
        username=username,
        password=password,
        is_active=False
    )
    confirmation = UserConfirmation.objects.create(user=user, code=generate_confirmation_code())
    return Response({'user_id': user.id, 'confirmation_code': confirmation.code}, status=status.HTTP_201_CREATED)

