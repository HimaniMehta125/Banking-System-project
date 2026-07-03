from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),

    path('login/', views.login_view, name='login'),
    path('signup/', views.signup, name='signup'),
    path('logout/', views.logout_view, name='logout'),

    path('customer-dashboard/', views.customer_dashboard, name='customer_dashboard'),
    path('manager-dashboard/', views.manager_dashboard, name='manager_dashboard'),
    path('admin-dashboard/', views.admin_dashboard, name='admin_dashboard'),

    path('profile/', views.profile, name='profile'),

    path('deposit/', views.deposit_money, name='deposit'),
    path('withdraw/', views.withdraw_money, name='withdraw'),
    path('history/', views.transaction_history, name='history'),
    path('transfer/', views.transfer_money, name='transfer'),

    path('delete-user/<int:user_id>/', views.delete_user, name='delete_user'),
    path('make-manager/<int:user_id>/', views.make_manager, name='make_manager'),
    path('make-customer/<int:user_id>/', views.make_customer, name='make_customer'),

    path('pending-requests/', views.pending_requests, name='pending_requests'),
    path('approve-request/<int:account_id>/', views.approve_request, name='approve_request'),

    path('email-statement/', views.email_statement, name='email_statement'),
]