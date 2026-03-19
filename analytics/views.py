from django.shortcuts import render
from django.contrib.auth.decorators import login_required
from django.http import JsonResponse
from borrowing.models import BorrowRecord
from catalog.models import Book
from users.models import User
from fines.models import Fine
from django.db.models import Count


@login_required
def analytics_dashboard_view(request):
    if request.user.role not in ('librarian', 'admin'):
        from django.shortcuts import redirect
        return redirect('users:dashboard')
    context = {
        'total_books': Book.objects.count(),
        'total_members': User.objects.filter(role='member').count(),
        'total_borrows': BorrowRecord.objects.count(),
        'active_borrows': BorrowRecord.objects.filter(status='active').count(),
        'overdue_borrows': BorrowRecord.objects.filter(status='overdue').count(),
        'total_fines': Fine.objects.filter(status='unpaid').count(),
    }
    return render(request, 'analytics/dashboard.html', context)


@login_required
def borrow_stats_api(request):
    data = BorrowRecord.objects.values('borrow_date__month').annotate(
        count=Count('id')
    ).order_by('borrow_date__month')
    return JsonResponse(list(data), safe=False)


@login_required
def popular_books_api(request):
    data = Book.objects.annotate(
        borrow_count=Count('copies__borrow_records')
    ).order_by('-borrow_count')[:10].values('title', 'borrow_count')
    return JsonResponse(list(data), safe=False)
