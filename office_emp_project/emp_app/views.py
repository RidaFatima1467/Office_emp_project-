from django.shortcuts import render, redirect
from .models import Employee, Department, Role
from django.db.models import Q

# Home Page
def index(request):
    return render(request, 'index.html')


# View All Employees
def all_emp(request):
    emps = Employee.objects.all()
    context = {
        'emps': emps
    }
    return render(request, 'view_all_emp.html', context)


# Add Employee
def add_emp(request):

    if request.method == 'POST':

        first_name = request.POST['first_name']
        last_name = request.POST['last_name']
        salary = request.POST['salary']
        bonus = request.POST['bonus']
        phone = request.POST['phone']
        hire_date = request.POST['hire_date']

        # Existing dropdown values
        dept_id = request.POST.get('dept')
        role_id = request.POST.get('role')

        # New text fields
        new_department = request.POST.get('new_department')
        new_role = request.POST.get('new_role')

        # Department
        if new_department:
            dept, created = Department.objects.get_or_create(
                name=new_department
            )
        else:
            dept = Department.objects.get(id=dept_id)

        # Role
        if new_role:
            role, created = Role.objects.get_or_create(
                name=new_role
            )
        else:
            role = Role.objects.get(id=role_id)

        # Save Employee
        new_emp = Employee(
            First_name=first_name,
            Last_name=last_name,
            Salary=salary,
            Bonus=bonus,
            phone=phone,
            hire_date=hire_date,
            dept=dept,
            role=role
        )

        new_emp.save()

        return redirect('all_emp')

    context = {
        'departments': Department.objects.all(),
        'roles': Role.objects.all(),
    }

    return render(request, 'add_emp.html', context)
# Remove Employee
def remove_emp(request):

    if request.method == "POST":
        emp_id = request.POST.get("emp_id")

        Employee.objects.filter(id=emp_id).delete()

        return redirect("all_emp")

    context = {
        "employees": Employee.objects.all()
    }

    return render(request, "remove_emp.html", context)

#filter employee

def filter_emp(request):

    if request.method == "POST":

        name = request.POST.get("name")
        dept = request.POST.get("dept")
        role = request.POST.get("role")

        emps = Employee.objects.all()

        # Filter by Name
        if name:
            emps = emps.filter(
                Q(First_name__icontains=name) |
                Q(Last_name__icontains=name)
            )

        # Filter by Department
        if dept:
            emps = emps.filter(
                dept__name__icontains=dept
            )

        # Filter by Role
        if role:
            emps = emps.filter(
                role__name__icontains=role
            )

        context = {
            "emps": emps
        }

        # Filter hone ke baad View All Employee page open hoga
        return render(request, "view_all_emp.html", context)

    # Pehli baar sirf filter page open hoga
    return render(request, "filter_emp.html")
