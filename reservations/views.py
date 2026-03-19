from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .models import ReadingRoom, Seat, SeatBooking


@login_required
def seat_map_view(request):
    rooms = ReadingRoom.objects.filter(is_active=True).prefetch_related('seats')
    return render(request, 'reservations/seat_map.html', {'rooms': rooms})


@login_required
def book_seat_view(request):
    if request.method == 'POST':
        seat_id = request.POST.get('seat_id')
        date = request.POST.get('date')
        start_time = request.POST.get('start_time')
        end_time = request.POST.get('end_time')
        seat = get_object_or_404(Seat, id=seat_id)
        if seat.is_available_for(date, start_time, end_time):
            SeatBooking.objects.create(
                user=request.user,
                seat=seat,
                date=date,
                start_time=start_time,
                end_time=end_time,
            )
            messages.success(request, f'Seat {seat.seat_number} booked successfully!')
        else:
            messages.error(request, 'Seat is not available for the selected time.')
        return redirect('reservations:my_bookings')
    seats = Seat.objects.filter(is_active=True).select_related('room')
    return render(request, 'reservations/book_seat.html', {'seats': seats})


@login_required
def my_bookings_view(request):
    bookings = request.user.seat_bookings.all().order_by('-date')
    return render(request, 'reservations/my_bookings.html', {'bookings': bookings})


@login_required
def cancel_booking_view(request, pk):
    booking = get_object_or_404(SeatBooking, pk=pk, user=request.user)
    if request.method == 'POST':
        booking.status = 'cancelled'
        booking.save()
        messages.success(request, 'Booking cancelled successfully!')
        return redirect('reservations:my_bookings')
    return render(request, 'reservations/cancel_booking.html', {'booking': booking})