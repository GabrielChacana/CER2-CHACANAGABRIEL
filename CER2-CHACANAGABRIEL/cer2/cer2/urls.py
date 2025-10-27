"""
URL configuration for cer2 project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path

from core import views

from django.contrib.auth import views as auth_views
from core.forms import CustomLoginForm

urlpatterns = [
    path('', views.home, name="home"),
    path('eventos/', views.eventos, name="eventos"),
    path('comentario/', views.comentario, name="comentario"),
    path('admin/', admin.site.urls),
    path('login/', auth_views.LoginView.as_view(template_name = 'core/login.html', form_class=CustomLoginForm), name="login"),
    path('logout/', auth_views.LogoutView.as_view(next_page = 'home'), name="logout"),
    path('registro/', views.registro, name="registro"),

    path('evento/registrar/<int:evento_id>/', views.registrar_evento, name='registrar_evento'),

    path('evento/anular/<int:evento_id>/', views.anular_evento, name='anular_evento'),
]
 