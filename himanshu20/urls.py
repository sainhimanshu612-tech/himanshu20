"""
URL configuration for himanshu20 project.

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
from app1 import views
from django.conf.urls.static import static
from django.conf import settings
urlpatterns = [
    path('admin/', admin.site.urls),
    path("",views.home,name="home"),
    path("login/",views.login,name="login"),
    path("register/",views.register,name="register"),
    path("logout/",views.logout,name="logout"),
    path("profile/",views.profile,name="profile"),
    path("edit/",views.edit,name="edit"),
    path("button/",views.button,name="button"),
    path("chart/",views.chart,name="chart"),
    path("element/",views.element,name="element"),
    path("form/",views.form,name="form"),
    path("index/",views.index,name="index"),
    path("signin/",views.signin,name="signin"),
    path("signup/",views.signup,name="signup"),
    path("table/",views.table,name="table"),
    path("typography/",views.typography,name="typography"),
    path("widget/",views.widget,name="widget"),
    path("blank/",views.blank,name="blank"),
    path("logindata/",views.logindata,name="logindata"),
    path("registerdata/",views.registerdata,name="registerdata"),
    path("profiledata/",views.profiledata,name="profiledata"),
    path("deep/<int:id>",views.deep,name="deep"),
    path("logoutdata/",views.logoutdata,name="logoutdata"),
    
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)