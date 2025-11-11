from django.urls import path
from Guest import views
app_name="Guest"
urlpatterns = [
     path('UserRegistration/',views.UserReg,name="UserReg"),
     path('ajaxplace/',views.ajaxplace,name="ajaxplace"),
     path('Login/',views.Login,name="Login"),
     path('',views.index,name="index"),

     
     


]