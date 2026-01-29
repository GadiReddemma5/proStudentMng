from django.urls import path

from student.views import *

app_name='student'
urlpatterns = [
    path('login/',login,name='login'),
    path('',signup,name='signup'),
    path('resetpassword/',reset_password,name="resetpswd"),
    path('home/',home, name='home'),
    path('add/',add_student, name='add_student'),
    path('edit/<int:id>/',edit_student, name='edit_student'),
    path('delete/<int:id>/',delete_student, name='delete_student'),
    path('courses/',manage_courses, name='manage_courses'),
    path('courses_add/',add_course, name='add_courses'),
    path('course_delete/<int:id>',delete_course,name='delete_course'),
]
