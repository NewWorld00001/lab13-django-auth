from django.urls import path
from . import views

urlpatterns = [
    path('', views.home_view, name='home'),
    path('register/', views.register_view, name='register'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('post/create/', views.create_post_view, name='create_post'),
    path('post/edit/<int:pk>/', views.edit_post_view, name='edit_post'),
    path('post/delete/<int:pk>/', views.delete_post_view, name='delete_post'),
    path('profile/', views.profile_view, name='profile'),
]
