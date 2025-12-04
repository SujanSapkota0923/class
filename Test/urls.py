from django.contrib import admin
from django.urls import path, include
from apps.User.views import HomeView

urlpatterns = [
    path('admin/', admin.site.urls),
    path('website/', HomeView.as_view(), name="home"),
    path('user/', include('apps.User.urls')),
    path('', include('apps.website.urls')),
]
