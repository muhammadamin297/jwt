from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework.permissions import IsAuthenticated
from django.contrib.auth.models import User

from .serializers import CustomTokenObtainPairSerializer


# 1) Login orqali token + role qaytarish
class CustomTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer


# 2) Refresh orqali token + role qaytarish
class CustomTokenRefreshView(TokenRefreshView):
    def post(self, request, *args, **kwargs):
        response = super().post(request, *args, **kwargs)
        if response.status_code == 200:
            refresh = RefreshToken(request.data.get("refresh"))
            user_id = refresh.access_token.payload.get("user_id")
            u = User.objects.get(id=user_id)
            role = u.groups.first().name if u.groups.exists() else "user"
            response.data["role"] = role
        return response


# 3) Protected API orqali user info + role qaytarish
class ProfileView(APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        role = request.user.groups.first().name if request.user.groups.exists() else "user"
        return Response({
            "username": request.user.username,
            "email": request.user.email,
            "role": role
        })
