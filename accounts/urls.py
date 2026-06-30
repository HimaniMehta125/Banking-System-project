from django.urls import path
from . import views

urlpatterns = [
    path('', views.home),

    path('signup/', views.signup),
    path('login/', views.login_view),
    path('logout/', views.logout_view),

    path('customer-dashboard/', views.customer_dashboard),
    path('manager-dashboard/', views.manager_dashboard),
    path('admin-dashboard/', views.admin_dashboard),

    path('deposit/', views.deposit_money),
    path('withdraw/', views.withdraw_money),
    path('history/', views.transaction_history),
    path('transfer/', views.transfer_money),

    path('delete-user/<int:user_id>/', views.delete_user),
    path('make-manager/<int:user_id>/', views.make_manager),
    path('make-customer/<int:user_id>/', views.make_customer),

    path(
    'pending-requests/',
    views.pending_requests,
    name='pending_requests'
),

path(
    'approve-request/<int:account_id>/',
    views.approve_request,
    name='approve_request'
),
]

