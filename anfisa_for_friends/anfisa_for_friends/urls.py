from django.contrib import admin
from django.urls import path, include
from django.conf import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('homepage.urls', namespace='homepage')),
    path('ice_cream/', include('ice_cream.urls', namespace='ice_cream')),
    path('about/', include('about.urls', namespace='about')),
        urlpatterns += (path('__debug__/', include(debug_toolbar.urls)),) 
]

if settings.DEBUG:
    import debug_toolbar