from django.shortcuts import render
from .forms import EmployeeFrom
# from pulse import forms

# Create your views here.
def emp(request):
    f=EmployeeFrom

    if request.method=='POST':
        f=EmployeeFrom(request.POST)
        if f.is_valid():
            f.save()
    return render(request,'empform.html',{'form': f})


