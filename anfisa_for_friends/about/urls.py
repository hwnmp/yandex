from django.urls import path

from . import views

app_name = 'about'

urlpatterns = [
    path('', views.description, name='description'),
    url(r'^admin/', admin.site.urls),
]
