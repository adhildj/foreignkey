from django.urls import path, include
from . import views
urlpatterns = [
    path('', views.home, name='home'),
    path('add_course/', views.add_course, name='add_course'),
    path('add_course_db/', views.add_course_db, name='add_course_db'),
    path('add_student/', views.add_student, name='add_student'),
    path('add_student_db/', views.add_student_db, name='add_student_db'),
    path('show_details/', views.show_details, name='show_details'),
    path('edit/<int:id>/', views.edit, name='edit'),
    path('edit_db/<int:id>/', views.edit_db, name='edit_db'),
    path('delete/<int:id>/', views.delete_student, name='delete_student'),
    path('reg/', views.reg, name='reg'),
]