from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.views.decorators.cache import never_cache
from django.http import HttpResponseRedirect
from .models import User
from .forms import LoginForm, RegisterForm, EditProfileForm

def login_view(request):
    if request.user.is_authenticated:
        return redirect('users:dashboard')
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data['username']
            password = form.cleaned_data['password']
            user = authenticate(
                request,
                username=username,
                password=password,
                backend='django.contrib.auth.backends.ModelBackend'
            )
            if user:
                login(request, user, backend='django.contrib.auth.backends.ModelBackend')
                messages.success(request, f'Welcome back, {user.username}!')
                return redirect('users:dashboard')
            else:
                messages.error(request, 'Invalid username or password.')
    else:
        form = LoginForm()
    return render(request, 'users/login.html', {'form': form})




@never_cache
def logout_view(request):
    logout(request)
    messages.success(request, 'Logged out successfully.')
    response = HttpResponseRedirect('/users/login/')
    response['Cache-Control'] = 'no-cache, no-store, must-revalidate'
    response['Pragma'] = 'no-cache'
    response['Expires'] = '0'
    return response

def register_view(request):
    if request.user.is_authenticated:
        return redirect('users:dashboard')
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            # Specify the backend explicitly
            login(request, user, backend='django.contrib.auth.backends.ModelBackend')
            messages.success(request, 'Account created successfully!')
            return redirect('users:dashboard')
    else:
        form = RegisterForm()
    return render(request, 'users/register.html', {'form': form})

@login_required
def profile_view(request):
    borrow_records = request.user.borrow_records.all()[:5]
    fines = request.user.fines.filter(status='unpaid')
    context = {
        'user': request.user,
        'borrow_records': borrow_records,
        'fines': fines,
    }
    return render(request, 'users/profile.html', context)


@login_required
def edit_profile_view(request):
    if request.method == 'POST':
        form = EditProfileForm(request.POST, request.FILES, instance=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, 'Profile updated successfully!')
            return redirect('users:profile')
    else:
        form = EditProfileForm(instance=request.user)
    return render(request, 'users/edit_profile.html', {'form': form})


@login_required
def dashboard_view(request):
    user = request.user
    context = {}

    if user.role == 'member':
        context = {
            'active_borrows': user.borrow_records.filter(status='active').count(),
            'overdue_books': user.borrow_records.filter(status='overdue').count(),
            'unpaid_fines': user.fines.filter(status='unpaid').count(),
            'recent_borrows': user.borrow_records.all()[:5],
            'notifications': user.notifications.filter(status='unread')[:5],
        }
    elif user.role in ('librarian', 'admin'):
        from catalog.models import Book
        from borrowing.models import BorrowRecord
        from fines.models import Fine
        context = {
            'total_books': Book.objects.count(),
            'total_members': User.objects.filter(role='member').count(),
            'active_borrows': BorrowRecord.objects.filter(status='active').count(),
            'overdue_books': BorrowRecord.objects.filter(status='overdue').count(),
            'unpaid_fines': Fine.objects.filter(status='unpaid').count(),
            'recent_borrows': BorrowRecord.objects.all()[:5],
        }

    return render(request, 'users/dashboard.html', context)


@login_required
def member_list_view(request):
    if request.user.role not in ('librarian', 'admin'):
        messages.error(request, 'Access denied.')
        return redirect('users:dashboard')
    members = User.objects.filter(role='member').order_by('-date_joined')
    return render(request, 'users/member_list.html', {'members': members})


@login_required
def member_detail_view(request, pk):
    if request.user.role not in ('librarian', 'admin'):
        messages.error(request, 'Access denied.')
        return redirect('users:dashboard')
    member = get_object_or_404(User, pk=pk)
    borrow_records = member.borrow_records.all()
    fines = member.fines.all()
    context = {
        'member': member,
        'borrow_records': borrow_records,
        'fines': fines,
    }
    return render(request, 'users/member_detail.html', context)