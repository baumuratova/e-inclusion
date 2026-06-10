from django.urls import path
from . import views
from .views import lecture_detail

urlpatterns = [
    path('', views.index, name='main'),
    path('registration', views.registration, name='registration'),
    path('authorization', views.authorization, name='authorization'),
    path('courses', views.courses, name='courses'),
    path('home/', views.home_page, name='home_page'),
    path('lecture_py/', views.lecture_py, name='lecture_py'),
    path('lecture/<int:lecture_id>/', lecture_detail, name='lecture_detail'),
]