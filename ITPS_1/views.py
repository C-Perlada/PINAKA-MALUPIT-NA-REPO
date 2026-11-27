from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login
from django.contrib.auth.models import User


def login_page(request):
    error = ''

    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=email,
            password=password
        )

        if user is not None:
            login(request, user)

            if not request.POST.get('remember'):
                request.session.set_expiry(0)

            return redirect('ITPS_1:login')

        error = 'Invalid email or password.'

    return render(request, 'ITPS_1/itps1.html', {
        'error': error
    })


def register_page(request):
    error = ''

    if request.method == 'POST':
        fullname = request.POST.get('fullname')
        email = request.POST.get('email')
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')
        terms = request.POST.get('terms')

        if not all([fullname, email, password, confirm_password]):
            error = 'Please complete all fields.'

        elif not terms:
            error = 'Please accept the terms and conditions.'

        elif User.objects.filter(email=email).exists():
            error = 'Email is already registered.'

        elif len(password) < 8 or not any(c.isdigit() for c in password):
            error = 'Password must have at least 8 characters and one number.'

        elif password != confirm_password:
            error = 'Passwords do not match.'

        else:
            user = User.objects.create_user(
                username=email,
                email=email,
                password=password,
                first_name=fullname
            )

            return redirect('ITPS_1:login')

    return render(request, 'ITPS_1/register.html', {
        'error': error
    })
