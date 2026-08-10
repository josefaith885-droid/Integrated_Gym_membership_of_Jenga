from django.urls import path
from Authapp import views

urlpatterns = [
    path('',views.Home,name="Home"),
    path('signup',views.signup,name="signup"),
    path('login', views.login,name="login"),
    path('logout',views.logout,name="logout"),
    path('Contact',views.Contact,name="Contact"),
    path('Enrollment',views.Enrollment,name="Enrollment"),
    path('join',views.enroll,name="enroll"),
]