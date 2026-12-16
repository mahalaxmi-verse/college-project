from django.shortcuts import render

# Create your views here.

from django.shortcuts import render, redirect
from django.contrib import messages

from .models import Course, Contact


def home(request):

    courses = Course.objects.all()[:3]

    context = {
        'courses': courses,
    }

    return render(request, 'home.html', context)


def courses(request):

    all_courses = Course.objects.all().order_by('-created_at')

    context = {
        'courses': all_courses,
    }

    return render(request, 'courses.html', context)


def contact(request):

    if request.method == 'POST':

        name = request.POST.get('name', '').strip()
        email = request.POST.get('email', '').strip()
        subject = request.POST.get('subject', '').strip()
        message = request.POST.get('message', '').strip()

        if not all([name, email, subject, message]):

            messages.error(
                request,
                'Please fill in all fields.'
            )

        else:

            Contact.objects.create(
                name=name,
                email=email,
                subject=subject,
                message=message
            )

            messages.success(
                request,
                'Your message has been submitted successfully!'
            )

            return redirect('contact')

    return render(request, 'contact.html')
