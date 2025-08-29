from django.urls import path
from . import views
from django.contrib.auth import views as auth_views

urlpatterns = [
    # Public pages
    path('', views.home, name='home'),
    path('cars/<int:car_id>/', views.car_detail, name='car_detail'),
    path('inquiry-success/<int:car_id>/', views.inquiry_success, name='inquiry_success'),
    
    # Authentication
    path('login/', auth_views.LoginView.as_view(template_name='login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('signup/', views.signup_view, name='signup'),
    
    # Admin pages
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),
    path('cars/add/', views.add_car, name='add_car'),
    path('cars/<int:car_id>/edit/', views.edit_car, name='edit_car'),
    path('cars/<int:car_id>/delete/', views.delete_car, name='delete_car'),
    
    # Inquiry management
    path('inquiries/', views.inquiries_list, name='inquiries_list'),
    path('inquiries/<int:inquiry_id>/update-status/', views.update_inquiry_status, name='update_inquiry_status'),
    
    # Test route
    path('test-static/', views.test_static, name='test_static'),
    path('debug/', views.debug_static, name='debug_static'),
]