from django.shortcuts import render, redirect
from django.contrib import messages

from .models import DonationCause, Donation


def donate_home(request):
    causes = DonationCause.objects.filter(is_active=True)

    if request.method == 'POST':
        cause_id = request.POST.get('cause')
        cause = DonationCause.objects.filter(pk=cause_id).first() if cause_id else None

        Donation.objects.create(
            donor_name=request.POST.get('donor_name', ''),
            email=request.POST.get('email', ''),
            phone=request.POST.get('phone', ''),
            amount=request.POST.get('amount', 0),
            cause=cause,
            message=request.POST.get('message', ''),
            is_anonymous=request.POST.get('is_anonymous') == 'on',
        )
        messages.success(request, 'Thank you for your generous donation!')
        return redirect('donate:success')

    return render(request, 'donate/home.html', {'causes': causes})


def donate_success(request):
    return render(request, 'donate/success.html')
