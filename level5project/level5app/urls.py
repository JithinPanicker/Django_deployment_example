from django.urls import path
from level5app import views



app_name = "level5app"

urlpatterns = [
    path("register/",views.register,name ="register"),
    path("user_login/",views.user_login,name="user_login")
]