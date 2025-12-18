from django.urls import path
from . import views

urlpatterns = [
    path('', views.signin, name='signin'),
    path('profile/', views.profile, name='profile'),
    path('dashboard/', views.dashboard, name='dashboard'),
    path('workout/', views.workout, name='workout'),
    path('exercise/', views.exercise, name='exercise'),
    path('water/', views.water, name='water'),
    path('progress/', views.progress, name='progress'),
    path('blog/', views.blog, name='blog'),
]