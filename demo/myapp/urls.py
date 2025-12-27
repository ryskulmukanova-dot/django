from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('zametki/', views.todo_list_view, name='todo_list'),
    path('login/', views.user_login, name='login'),
    path('signup/', views.signup, name='signup'),
    path('logout/', views.logout_view, name='logout'),
    path('course/<int:course_id>/', views.course_page_view, name='course'),
    path('test/', views.test_page_view, name='test'),
]

