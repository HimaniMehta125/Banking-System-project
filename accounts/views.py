from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login, logout
from .models import BankAccount, Transaction
from decimal import Decimal


def signup(request):
    if request.method == "POST":

        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        role = request.POST['role']
        if User.objects.filter(username=username).exists():
            return render(request, 'signup.html', {
                'error': 'Username already exists'
            })

        user = User.objects.create_user(
            username=username,
            email=email,
            password=password
        )

        # Customer direct approved
        if role == "customer":
            status = "approved"
        else:
            status = "pending"

        account = BankAccount.objects.create(
            user=user,
            role=role,
            approval_status=status,
            balance=0
        )

        account.account_number = f"ACC{1000 + account.id}"
        account.save()

        # Customer direct login page
        if role == "customer":
            return redirect('/')

        # Admin/Manager request message
        return render(request, "request_sent.html")

    return render(request, 'signup.html')

def login_view(request):
    if request.method == "POST":

        username = request.POST['username']
        password = request.POST['password']

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            account, created = BankAccount.objects.get_or_create(
                user=user,
                defaults={
                    'role': 'customer',
                    'balance': 0
                }
            )

            if account.role in ['admin', 'manager'] and account.approval_status == 'pending':
                return render(request, 'pending_approval.html')

            login(request, user)

            if account.role == "admin":
                return redirect('/admin-dashboard/')

            elif account.role == "manager":
                return redirect('/manager-dashboard/')

            else:
                return redirect('/customer-dashboard/')

    return render(request, 'login.html')

def home(request):
    return render(request, 'home.html')

from django.contrib.auth.decorators import login_required

@login_required(login_url='/login/')
def customer_dashboard(request):

    account, created = BankAccount.objects.get_or_create(
        user=request.user,
        defaults={
            'role': 'customer',
            'balance': 0
        }
    )

    return render(
        request,
        'customer_dashboard.html',
        {'account': account}
    
    )
def manager_dashboard(request):
    return render(request, 'manager_dashboard.html')


def admin_dashboard(request):

    users = User.objects.all()

    total_users = User.objects.count()
    total_customers = BankAccount.objects.filter(role='customer').count()
    total_managers = BankAccount.objects.filter(role='manager').count()

    total_balance = 0

    for account in BankAccount.objects.all():
        total_balance += account.balance

    recent_transactions = Transaction.objects.all().order_by('-date')[:5]

    context = {
        'users': users,
        'total_users': total_users,
        'total_customers': total_customers,
        'total_managers': total_managers,
        'total_balance': total_balance,
        'recent_transactions': recent_transactions,
    }

    return render(request, 'admin_dashboard.html', context)

def logout_view(request):
    logout(request)
    return redirect('/login/')



def deposit_money(request):

    account = BankAccount.objects.get(user=request.user)

    if request.method == "POST":

        amount = Decimal(request.POST['amount'])

        if amount > 0:
            account.balance += amount
            account.save()

            Transaction.objects.create(
                account=account,
                transaction_type='Deposit',
                amount=amount
            )

        return redirect('/customer-dashboard/')

    return render(request, 'deposit.html')


def withdraw_money(request):

    account = BankAccount.objects.get(user=request.user)

    if request.method == "POST":

        amount = Decimal(request.POST['amount'])

        if amount > 0 and account.balance >= amount:

            account.balance -= amount
            account.save()

            Transaction.objects.create(
                account=account,
                transaction_type='Withdraw',
                amount=amount
            )

        return redirect('/customer-dashboard/')

    return render(request, 'withdraw.html')



def transfer_money(request):

    sender = BankAccount.objects.get(user=request.user)

    if request.method == "POST":

        receiver_account = request.POST['account_number']
        amount = Decimal(request.POST['amount'])

        try:
            receiver = BankAccount.objects.get(
                account_number=receiver_account
            )

            if amount > 0 and sender.balance >= amount:

                sender.balance -= amount
                receiver.balance += amount

                sender.save()
                receiver.save()

                Transaction.objects.create(
                    account=sender,
                    transaction_type="Withdraw",
                    amount=amount
                )

                Transaction.objects.create(
                    account=receiver,
                    transaction_type="Deposit",
                    amount=amount
                )

                return redirect('/customer-dashboard/')

        except BankAccount.DoesNotExist:
            pass

    return render(request, 'transfer.html')


def transaction_history(request):

    account = BankAccount.objects.get(user=request.user)

    transactions = Transaction.objects.filter(
        account=account
    ).order_by('-date')

    return render(
        request,
        'history.html',
        {'transactions': transactions}
    )

def delete_user(request, user_id):

    user = User.objects.get(id=user_id)

    if user.username != "admin":
        user.delete()

    return redirect('/admin-dashboard/')



def make_manager(request, user_id):
    user = User.objects.get(id=user_id)

    account = BankAccount.objects.get(user=user)
    account.role = "manager"
    account.save()

    return redirect('/admin-dashboard/')


def make_customer(request, user_id):
    user = User.objects.get(id=user_id)

    account = BankAccount.objects.get(user=user)
    account.role = "customer"
    account.save()

    return redirect('/admin-dashboard/')




def pending_requests(request):
    requests = BankAccount.objects.filter(
        approval_status='pending'
    )

    return render(
        request,
        'pending_requests.html',
        {'requests': requests}
    )






def approve_request(request, account_id):

    account = BankAccount.objects.get(id=account_id)

    account.approval_status = 'approved'
    account.save()

    return redirect('pending_requests')


    from django.contrib.auth.decorators import login_required

@login_required(login_url='/login/')
def manager_dashboard(request):
    return render(request, 'manager_dashboard.html')