from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('users/', views.user_list, name='user_list'),
    path('users/add/', views.user_add, name='user_add'),
    path('users/<int:pk>/', views.user_detail, name='user_detail'),
    path('users/<int:pk>/update/', views.user_update, name='user_update'),
    path('users/<int:pk>/delete/', views.user_delete, name='user_delete'),

    path('rooms/', views.room_list, name='room_list'),
    path('rooms/<int:pk>/', views.room_detail, name='room_detail'),
    path('rooms/add/', views.room_add, name='room_add'),
    path('rooms/<int:pk>/update/', views.room_update, name='room_update'),
    path('rooms/<int:pk>/delete/', views.room_delete, name='room_delete'),

    path('employee/', views.employee_list, name='employee_list'),
    path('employee/<int:pk>/', views.employee_detail, name='employee_detail'),
    path('employee/add/', views.employee_add, name='employee_add'),
    path('employee/<int:pk>/update/', views.employee_update, name='employee_update'),
    path('employee/<int:pk>/delete/', views.employee_delete, name='employee_delete'),


    path('deals/', views.deal_list, name='deal_list'),
    path('deals/add/', views.deal_add, name='deal_add'),
    path('deals/<int:pk>/', views.deal_detail, name='deal_detail'),
    path('deals/<int:pk>/update/', views.deal_update, name='deal_update'),
    path('deals/<int:pk>/delete/', views.deal_delete, name='deal_delete'),


    path('roomtype/<int:pk>/', views.roomtype_detail, name='roomtype_detail'),
    path('roomtype/add/', views.roomtype_add, name='roomtype_add'),
    path('roomtype/<int:pk>/edit/', views.roomtype_update, name='roomtype_update'),
    path('roomtype/<int:pk>/delete/', views.roomtype_delete, name='roomtype_delete'),

    path('roomsize/<int:pk>/', views.roomsize_detail, name='roomsize_detail'),
    path('roomsize/add/', views.roomsize_add, name='roomsize_add'),
    path('roomsize/<int:pk>/update/', views.roomsize_update, name='roomsize_update'),
    path('roomsize/<int:pk>/delete/', views.roomsize_delete, name='roomsize_delete'),
]