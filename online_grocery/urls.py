"""
URL configuration for online_grocery project.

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

from myapp import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('',views.index,name='index'),
    path('contact/',views.contact,name='contact'),
    path('about/',views.about,name='about'),
    path('cart/',views.cart,name='cart'),
    path('login/',views.login,name='login'),
    path('product/',views.product,name='product'),
    path('contact_code/',views.contact_code),
    path('signup/',views.signup,name='signup'),
    path('signupcode/',views.signupcode,name='signupcode'),
    path('logincode/',views.logincode,name='logincode'),
    path('dashboard/',views.dashboard,name='dashboard'),
    path('contactdash/',views.contactdash,name='contactdash'),
]
