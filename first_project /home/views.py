from django.shortcuts import redirect, render
from django.http import HttpResponse
from .models import Department, Doctors
from .forms import BookingForm
from .forms import ContactForm
from django.contrib import messages

# Create your views here.


def index(request):

    return render(request, "home.html")


def about(request):
    return render(request, "about.html")


def booking(request):
    if request.method == "POST":
        form = BookingForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, "confirmation.html")
    form = BookingForm()
    dict_form = {"form": form}
    return render(request, "booking.html", dict_form)


def doctors(request):
    doc_dict = {"doctors": Doctors.objects.all()}
    return render(doctors, "doctors.html", doc_dict)


def contact(request):

    return render(request, "contact.html")


def department(request):
    dept_dict = {"dept": Department.objects.all()}
    return render(request, "department.html", dept_dict)
