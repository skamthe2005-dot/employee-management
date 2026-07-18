from django.contrib import admin
from django.urls import path , include
from .import views







urlpatterns = [
   

    path('index/',views.index,name='index'),
    path('login/',views.login_user,name='login_user'),
    path('', views.log_in,name="log_in"),
    
    path('view_employees/',views.view_employees,name='view_employees'),
    path('add_employee/',views.add_employee,name='add_employee'),
    path('remove_employee/',views.remove_employee,name='remove_employee'),
    path('remove_employee/<int:emp_id>/',views.remove_employee,name='remove_employee'),
    path('filter_employee/',views.filter_employee,name='filter_employee'),
    path('signup/',views.signup),
    
]
