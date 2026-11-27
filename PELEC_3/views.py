from django.shortcuts import render


def student_list(request):
    return render(request, 'PELEC_3/student_list.html')


def student_profile(request):
    return render(request, 'PELEC_3/student_profile.html')