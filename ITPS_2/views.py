
from django.shortcuts import render, redirect
from .models import Profile
from .forms import ProfileForm


def profile_page(request):

    profile, created = Profile.objects.get_or_create(
        pk=1,
        defaults={
            'name': 'Your Name',
            'bio': 'Welcome to my profile!',
        }
    )

    if request.method == 'POST':
        form = ProfileForm(
            request.POST,
            request.FILES,
            instance=profile
        )

        if form.is_valid():
            form.save()
            return redirect('ITPS_2:profile')

    else:
        form = ProfileForm(instance=profile)

    return render(request, 'ITPS_2/profile.html', {
        'profile': profile,
        'form': form,
    })