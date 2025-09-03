from rest_framework_simplejwt.serializers import TokenObtainPairSerializer

class CustomTokenObtainPairSerializer(TokenObtainPairSerializer):
    def validate(self, attrs):
        data = super().validate(attrs)
        # Agar foydalanuvchi gruppaga qo‘shilgan bo‘lsa → role
        data["role"] = self.user.groups.first().name if self.user.groups.exists() else "user"
        return data
