from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
from .models import BorrowRecord, BookReservation
from catalog.models import BookCopy, Book
from fines.models import Fine, FineSettings
import qrcode
import io
import base64


@login_required
def borrow_list_view(request):
    if request.user.role in ('librarian', 'admin'):
        records = BorrowRecord.objects.all().order_by('-borrow_date')
    else:
        records = request.user.borrow_records.all()
    return render(request, 'borrowing/borrow_list.html', {'records': records})


@login_required
def issue_book_view(request):
    if request.user.role not in ('librarian', 'admin'):
        messages.error(request, 'Access denied.')
        return redirect('borrowing:borrow_list')
    if request.method == 'POST':
        copy_id = request.POST.get('copy_id')
        user_id = request.POST.get('user_id')
        copy = get_object_or_404(BookCopy, id=copy_id, status='available')
        from users.models import User
        member = get_object_or_404(User, id=user_id)
        record = BorrowRecord.objects.create(
            user=member,
            book_copy=copy,
            issued_by=request.user,
        )
        copy.status = 'borrowed'
        copy.save()
        copy.book.available_copies -= 1
        copy.book.save()
        messages.success(request, f'Book issued to {member.username} successfully!')
        return redirect('borrowing:borrow_list')
    from users.models import User
    copies = BookCopy.objects.filter(status='available')
    members = User.objects.filter(role='member')
    return render(request, 'borrowing/issue_book.html', {'copies': copies, 'members': members})


@login_required
def return_book_view(request, pk):
    if request.user.role not in ('librarian', 'admin'):
        messages.error(request, 'Access denied.')
        return redirect('borrowing:borrow_list')
    record = get_object_or_404(BorrowRecord, pk=pk)
    if request.method == 'POST':
        record.return_date = timezone.now()
        record.status = 'returned'
        record.save()
        copy = record.book_copy
        copy.status = 'available'
        copy.save()
        copy.book.available_copies += 1
        copy.book.save()
        if record.is_overdue():
            try:
                settings_obj = FineSettings.objects.first()
                rate = settings_obj.fine_per_day if settings_obj else 2.00
                max_fine = settings_obj.max_fine_amount if settings_obj else 500.00
            except Exception:
                rate = 2.00
                max_fine = 500.00
            days = record.days_overdue()
            amount = min(days * float(rate), float(max_fine))
            Fine.objects.create(
                user=record.user,
                borrow_record=record,
                amount=amount,
                reason=f'Overdue by {days} days',
            )
            messages.warning(request, f'Book returned. Fine of ₹{amount} applied for {days} overdue days.')
        else:
            messages.success(request, 'Book returned successfully!')
        return redirect('borrowing:borrow_list')
    return render(request, 'borrowing/return_book.html', {'record': record})


@login_required
def borrow_history_view(request):
    records = request.user.borrow_records.all().order_by('-borrow_date')
    return render(request, 'borrowing/borrow_history.html', {'records': records})


@login_required
def generate_qr_view(request, copy_id):
    copy = get_object_or_404(BookCopy, id=copy_id)
    qr_data = f"LIBRARY|COPY|{copy.id}|{copy.copy_number}|{copy.book.title}"
    qr = qrcode.QRCode(version=1, box_size=10, border=4)
    qr.add_data(qr_data)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    buffer = io.BytesIO()
    img.save(buffer, format='PNG')
    qr_image = base64.b64encode(buffer.getvalue()).decode()
    return render(request, 'borrowing/qr_code.html', {'copy': copy, 'qr_image': qr_image})


@login_required
def qr_scan_view(request):
    return render(request, 'borrowing/qr_scan.html')


@login_required
def book_copies_view(request):
    if request.user.role not in ('librarian', 'admin'):
        messages.error(request, 'Access denied.')
        return redirect('borrowing:borrow_list')
    from catalog.models import BookCopy
    copies = BookCopy.objects.all().select_related('book')
    return render(request, 'borrowing/book_copies.html', {'copies': copies})