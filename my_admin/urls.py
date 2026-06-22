from django.urls import path,include
from . import views

urlpatterns = [

    path('',views.main_index,name='index'),
    path('my_login',views.my_login,name='my_login'),
    path('my_logout',views.my_logout,name='my_logout'),
    path('register',views.register,name='register'),
    path('admin_dashboard',views.admin_dashboard,name='admin_dashboard'),

    # ---------------------intern-ship------------------------------

    path('internship/admin',views.add_internship,name='add_internship'),
    path('internship/view/<int:id>/',views.view_internship,name='view_internship'),
    path('internship/delete/<int:id>/',views.delete_internship,name='delete_internship'),

    #------------------------------user-portion---------------------------------------
    path('user_dashboard',views.user_dashboard,name='user_dashboard'),
    path("internship-details/<int:id>/",views.internship_details,name="internship_details"
)
]
