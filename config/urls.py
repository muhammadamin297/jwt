from django.contrib import admin
from django.urls import path
from configapp.views import CustomTokenObtainPairView, CustomTokenRefreshView, ProfileView   # 🔥 qo‘shiladi

urlpatterns = [
    path('admin/', admin.site.urls),

    # JWT auth endpointlari 🔥
    path('api/login/', CustomTokenObtainPairView.as_view(), name='token_obtain_pair'),
    path('api/refresh/', CustomTokenRefreshView.as_view(), name='token_refresh'),
    path('api/profile/', ProfileView.as_view(), name='profile'),
]
