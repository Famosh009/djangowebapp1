from django.shortcuts import render, redirect
from .models import Member

def homeView(request):
    members = Member.objects.all()
    return render(request, 'home.html', {'members': members})

def add(request):
    return render(request, 'add.html')

def addrecord(request):
    firstname = request.POST['firstname']
    lastname = request.POST['lastname']
    member = Member(firstname=firstname, lastname=lastname)
    member.save()
    return redirect('home')

def update(request, id):
    member = Member.objects.get(id=id)
    return render(request, 'update.html', {'member': member})

def updaterecord(request, id):
    member = Member.objects.get(id=id)
    member.firstname = request.POST['firstname']
    member.lastname = request.POST['lastname']
    member.save()
    return redirect('home')

def delete(request, id):
    member = Member.objects.get(id=id)
    member.delete()
    return redirect('home')

# Create your views here.
