"""
URL configuration for mysite project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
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
from django.http import HttpResponse
from mytask import views

urlpatterns = [
    path('', views.home, name='home'),
    path('admin/', admin.site.urls),
    path('about/', views.about, name='about'),
    path('pricing/', views.pricing),
    
    # Blog post 
    path('create/', views.createblog, name='createblog'),
    
    # Category create
    path('create-category/', views.create_category, name='create_category'),

    # filterblog
    path('filterblog/', views.filter_blog, name='filterblog'),
    # blog detials
    path('detail/<int:blogid>/', views.detail_blog, name='detialblog'),
    # editblog
    path('edit/<int:blogid>/', views.edit_blog, name='editblog'),

    # day 6 [authentication]
    path('register/', views.register, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout, name='logout')
]
