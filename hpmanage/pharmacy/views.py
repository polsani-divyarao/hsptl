from django.shortcuts import render
from django.http import HttpResponse
from .models import doctor
from .models import patient

# Create your views here.
def home(request):
    return HttpResponse("Welcome to the Pharmacy Home Page")
def doctor_list(request):
    name=request.POST.get('name')
    age=request.POST.get('age')
    gender=request.POST.get('gender')
    specialization=request.POST.get('specialization')        
    contact=request.POST.get('contact')
    email=request.POST.get('email')
    address=request.POST.get('address')
    hire_date=request.POST.get('hire_date')
    salary=request.POST.get('salary')
    new_doctor=doctor(name=name,age=age,gender=gender,specialization=specialization,contact=contact,email=email,address=address,hire_date=hire_date,salary=salary)
    new_doctor.save()
    return HttpResponse("Doctor added successfully")
def list_doctors(request):
    return render(request, 'doctor.html')
def patient_list(request):
    name=request.POST.get('name')
    age=request.POST.get('age') 
    gender=request.POST.get('gender')
    contact=request.POST.get('contact')
    disease=request.POST.get('disease')
    address=request.POST.get('address')
    admitted_date=request.POST.get('admitted_date')
    discharge_date=request.POST.get('discharge_date')
    new_patient=patient(name=name,age=age,gender=gender,contact=contact,disease=disease,address=address,admitted_date=admitted_date,discharge_date=discharge_date)
    new_patient.save()
    return HttpResponse("Patient added successfully")
def list_patients(request):
    return render(request, 'patient.html')
def show_patients(request):
    patients = patient.objects.all()
    return render(request, 'showpatients.html', {'patients': patients})
def show_doctors(request):
    doctors = doctor.objects.all()
    return render(request, 'showdoctors.html', {'doctors': doctors})
def dashboard(request):
    return render(request, 'dashboard.html')
    





