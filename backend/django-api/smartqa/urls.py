from django.urls import path, include

urlpatterns = [
    path('api/', include('smartqa.api.urls')),
]