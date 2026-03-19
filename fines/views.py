from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from django.utils import timezone
import uuid
from .models import Fine, Payment


@login_required
def fine_list_view(request):
    if request.user.role in ('librarian', 'admin'):
        fines = Fine.objects.all().order_by('-issued_at')
    else:
        fines = request.user.fines.all().order_by('-issued_at')
    
    total_unpaid = sum(f.amount for f in fines if f.status == 'unpaid')
    return render(request, 'fines/fine_list.html', {
        'fines': fines,
        'total_unpaid': total_unpaid,
    })


@login_required
def pay_fine_view(request, pk):
    fine = get_object_or_404(Fine, pk=pk, user=request.user)
    
    if fine.status != 'unpaid':
        messages.warning(request, 'This fine is already paid or waived.')
        return redirect('fines:fine_list')
    
    if request.method == 'POST':
        payment_method = request.POST.get('payment_method')
        transaction_id = request.POST.get('transaction_id', '').strip()
        
        if not payment_method:
            messages.error(request, 'Please select a payment method.')
            return render(request, 'fines/pay_fine.html', {'fine': fine})
        
        # For UPI and Card, transaction ID is required
        if payment_method in ('upi', 'card') and not transaction_id:
            messages.error(request, 'Please enter the transaction ID.')
            return render(request, 'fines/pay_fine.html', {'fine': fine})
        
        # Generate transaction ID for cash payments
        if payment_method == 'cash':
            transaction_id = f'CASH-{uuid.uuid4().hex[:8].upper()}'
        
        # Create payment record
        Payment.objects.create(
            fine=fine,
            user=request.user,
            amount=fine.amount,
            payment_method=payment_method,
            transaction_id=transaction_id,
        )
        
        # Mark fine as paid
        fine.mark_paid()
        
        messages.success(request, f'Payment of ₹{fine.amount} successful! Transaction ID: {transaction_id}')
        return redirect('fines:payment_receipt', pk=fine.pk)
    
    return render(request, 'fines/pay_fine.html', {'fine': fine})


@login_required
def payment_receipt_view(request, pk):
    fine = get_object_or_404(Fine, pk=pk, user=request.user)
    payment = getattr(fine, 'payment', None)
    return render(request, 'fines/payment_receipt.html', {
        'fine': fine,
        'payment': payment,
    })


@login_required
def waive_fine_view(request, pk):
    if request.user.role not in ('librarian', 'admin'):
        messages.error(request, 'Access denied.')
        return redirect('fines:fine_list')
    fine = get_object_or_404(Fine, pk=pk)
    if request.method == 'POST':
        reason = request.POST.get('reason', 'Waived by librarian')
        fine.status = 'waived'
        fine.waived_by = request.user
        fine.notes = reason
        fine.save()
        messages.success(request, f'Fine of ₹{fine.amount} waived successfully.')
        return redirect('fines:fine_list')
    return render(request, 'fines/waive_fine.html', {'fine': fine})