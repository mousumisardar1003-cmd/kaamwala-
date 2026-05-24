from django.shortcuts import render, redirect, get_object_or_404   # ✅ added get_object_or_404
from .models import Worker
import razorpay
from django.conf import settings


def join_worker(request):
    if request.method == "POST":
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        service = request.POST.get('service')
        location = request.POST.get('location')
        image = request.FILES.get('image')

        Worker.objects.create(
            name=name,
            phone=phone,
            service=service,
            location=location,
            image=image   # ✅ IMPORTANT: you forgot this
        )

        return redirect('/')  # after submit go home

    return render(request, 'join_worker.html')


# 🔹 BOOK WORKER VIEW
def book_worker(request, id):
    worker = get_object_or_404(Worker, id=id)

    if request.method == 'POST':
        name = request.POST.get('name')
        phone = request.POST.get('phone')
        date = request.POST.get('date')

        # 🔥 For now just redirect (later we will save booking)
        return redirect('success')

    return render(request, 'booking.html', {'worker': worker})


# 🔹 SUCCESS PAGE
def success(request):
    return render(request, 'success.html')

def payment(request):

    client = razorpay.Client(auth=(
        settings.RAZORPAY_KEY_ID,
        settings.RAZORPAY_KEY_SECRET
    ))

    payment = client.order.create({
        "amount": 50000,
        "currency": "INR",
        "payment_capture": "1"
    })

    context = {
        'payment': payment,
        'key': settings.RAZORPAY_KEY_ID
    }

    return render(request, 'payment.html', context)