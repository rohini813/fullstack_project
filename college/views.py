from django.shortcuts import render, redirect
from django.contrib import messages
from .form import StudentForm
from .models import Student


def register(request):

    if request.method == "POST":

        form = StudentForm(request.POST)

        if form.is_valid():

            form.save()

            messages.success(request, "Student registered successfully!")

            return redirect('login')

    else:

        form = StudentForm()

    return render(
        request,
        "college/register.html",
        {'form': form}
    )


def login(request):

    if request.method == "POST":

        email = request.POST.get("email")
        phone = request.POST.get("phone")

        try:
            student = Student.objects.get(
                email=email,
                phone=phone
            )

            messages.success(request, "Login Successful!")

            return render(
                request,
                "college/home.html",
                {"student": student}
            )

        except Student.DoesNotExist:

            messages.error(request, "Invalid Email or Phone")

    return render(
        request,
        "college/login.html"
    )