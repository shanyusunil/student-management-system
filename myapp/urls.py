from django.urls import path
from .views import home, add_students , delete_student , update_students,register,user_login,user_logout

urlpatterns = [
    path('', home,name='home'),
    path('add/', add_students, name='add_students' ),
    path('delete/<int:id>/', delete_student, name='delete_student'),
    path('update/<int:id>/', update_students, name='update_students'),
    path('register/', register,name='register'),
    path('login/',user_login, name='login'),
    path('logout',user_logout, name='logout')
]

