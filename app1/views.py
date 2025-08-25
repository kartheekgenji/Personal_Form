from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib import messages
from .forms import PersonForm
import requests

def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            messages.success(request, "Account created successfully! Please log in.")
            return redirect("login") 
        else:
            messages.error(request, "Please correct the errors below.")
    else:
        form = UserCreationForm()
    
    return render(request, "app1/register.html", {"form": form})

@login_required(login_url="login")
def person_create(request):
    if request.method == "POST":
        form = PersonForm(request.POST, request.FILES)
        if form.is_valid():
         
            pincode = form.cleaned_data.get('pincode')
            if pincode and len(pincode) == 6:
                try:
                    response = requests.get(f"https://api.postalpincode.in/pincode/{pincode}")
                    data = response.json()
                    if data[0]['PostOffice']:
                        post = data[0]['PostOffice'][0]  
                        form.instance.village = post['Duppalapudi']
                        form.instance.district = post['Vizianagaram']
                        form.instance.state = post['Andhra Pradesh']
                        form.instance.country = post['India']
                except Exception as e:
                    print("Error fetching PIN data:", e)
            
            form.save()
            return redirect("success")
    else:
        form = PersonForm()
    return render(request, "app1/person_form.html", {"form": form})

@login_required(login_url="login")
def success(request):
    return render(request, "app1/success.html")
