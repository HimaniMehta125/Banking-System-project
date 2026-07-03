from decimal import Decimal
from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required

from .models import BankAccount, Transaction
from .utils import send_statement_email


# HOME
def home(request):
    return render(request, 'home.html')


# SIGNUP
def signup(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        if User.objects.filter(username=username).exists():
            return render(request, 'signup.html', {
                'error': 'Username already exists'
            })

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        BankAccount.objects.create(
            user=user,
            balance=0
        )

        return redirect('login')

    return render(request, 'signup.html')


# LOGIN
def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user:
            login(request, user)
            return redirect('customer_dashboard')

        return render(request, 'login.html', {
            'error': 'Invalid credentials'
        })

    return render(request, 'login.html')


# LOGOUT
def logout_view(request):
    logout(request)
    return redirect('login')


# DASHBOARD
@login_required
def customer_dashboard(request):
    account = BankAccount.objects.get(user=request.user)
    transactions = Transaction.objects.filter(
        account=account
    ).order_by('-date')

    return render(request, 'customer_dashboard.html', {
        'account': account,
        'transactions': transactions
    })


# DEPOSIT
@login_required
def deposit_money(request):
    if request.method == "POST":
        amount = Decimal(request.POST.get('amount'))

        account = BankAccount.objects.get(
            user=request.user
        )

        account.balance += amount
        account.save()

        Transaction.objects.create(
            account=account,
            amount=amount,
            transaction_type='deposit'
        )

        return redirect('customer_dashboard')

    return render(request, 'deposit.html')


# WITHDRAW
from decimal import Decimal
from django.contrib.auth.decorators import login_required
from django.shortcuts import render, redirect
from .models import BankAccount, Transaction

@login_required
def withdraw_money(request):
    if request.method == "POST":
        amount = Decimal(request.POST.get('amount'))

        account = BankAccount.objects.get(user=request.user)

        if amount <= 0:
            return render(request, 'withdraw.html', {
                'error': 'Enter a valid amount.'
            })

        if amount > account.balance:
            return render(request, 'withdraw.html', {
                'error': 'Insufficient balance.'
            })

        account.balance -= amount
        account.save()

        Transaction.objects.create(
            account=account,
            amount=amount,
            transaction_type='Withdraw'
        )

        return redirect('customer_dashboard')

    return render(request, 'withdraw.html')
# HISTORY
@login_required
def transaction_history(request):
    return render(request, 'history.html')


# TRANSFER
@login_required
def transfer_money(request):
    return render(request, 'transfer.html')


# PROFILE
@login_required
def profile(request):
    return render(request, 'profile.html')


# EMAIL STATEMENT
@login_required
def email_statement(request):
    account = BankAccount.objects.get(
        user=request.user
    )

    try:
        send_statement_email(account)
        message = "Email sent successfully!"
    except Exception as e:
        message = f"Error: {e}"
        print("EMAIL ERROR:", e)

    return render(request, 'email_statement.html', {
        'message': message
    })


# MANAGER
def manager_dashboard(request):
    return render(request, 'manager_dashboard.html')


# ADMIN
def admin_dashboard(request):
    return render(request, 'admin_dashboard.html')


def delete_user(request, user_id):
    return redirect('admin_dashboard')


def make_manager(request, user_id):
    return redirect('admin_dashboard')


def make_customer(request, user_id):
    return redirect('admin_dashboard')


def pending_requests(request):
    return render(request, 'pending.html')


def approve_request(request, account_id):
    return redirect('manager_dashboard')