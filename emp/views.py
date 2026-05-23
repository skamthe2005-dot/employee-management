from django.shortcuts import render ,HttpResponse ,redirect
from django.db.models import Q
from .models import employee,Role,department
from datetime import datetime




def index(request):
    return render(request,'index.html')






def view_employees(request):
    emps=employee.objects.all()
    context={
        'emps':emps
    }
    print(context)
    return render(request,'view_emp.html',context)


def add_employee(request):

    if request.method == 'POST':

        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        dept = int(request.POST['dept'])
        salary = int(request.POST['salary'])
        bonus = int(request.POST['bonus'])
        role = int(request.POST['role'])
        phone = int(request.POST['phone'])
       

        new_emp = employee(
            first_name=first_name,
            last_name=last_name,
            dept=department.objects.get(id=dept),
            salary=salary,
            bonus=bonus,
            role=Role.objects.get(id=role),
            phone=phone,
           
        )

        new_emp.save()

        return redirect('view_employees')

    elif request.method == 'GET':
        return render(request, 'add_emp.html')

    else:
        return HttpResponse("An Error Occurred")


def remove_employee(request,emp_id=0):
    if emp_id:
        try:
            emp_to_be_removed=employee.objects.get(id=emp_id)
            emp_to_be_removed.delete()
            return HttpResponse("Employee Removed Successfully")
        except:
            return HttpResponse("Please enter a valid Employee ID")
    emps = employee.objects.all()
    context = {
        'emps':emps
    }
    
    return render(request,'remove_emp.html',context)     
    

def filter_employee(request):
    if request.method =='POST':
        name = request.POST['name']
        dept = request.POST['dept']
        role = request.POST['role']
        emps = employee.objects.all()
        if name:
            emps=emps.filter(Q(first_name__icontains=name) | Q(last_name__icontains=name))
        if dept:
            emps=emps.filter(dept__name__icontains=dept)
        if role:
            emps=emps.filter(role__name__icontains=role)
        
        context={
            'emps': emps
        }
        return render(request,'view_emp.html',context)
    
    elif request.method=='GET':
        return render(request,'filter_emp.html')
    
    else:
        return HttpResponse("An Error Occurred")
