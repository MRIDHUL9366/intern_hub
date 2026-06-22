from django.shortcuts import render,redirect
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth import authenticate, login
from .models import Internship




def main_index(request):
    return render(request, 'main_index.html')



def my_login(request):

    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            request,
            username=username,
            password=password
        )
        #user123 -- user login
        # mridhul@123 -- admin

        if user is not None and user.is_superuser:
            login(request, user)
            messages.success(request, "Login successful!")
            return redirect('admin_dashboard')

        elif user is not None:
            login(request, user)
            messages.success(request, "Login successful!")
            return redirect('user_dashboard')

        else:
            messages.error(request, "Invalid username or password!")

    return render(request, 'my_login.html')



def my_logout(request):
    return redirect("index")



def register(request):

    if request.method == "POST":
        first_name = request.POST.get("first_name")
        email = request.POST.get("email")
        username = request.POST.get("username")
        password = request.POST.get("password")
        confirm_password = request.POST.get("confirm_password")

        if password != confirm_password:
            messages.error(request, "Passwords do not match!")
            return redirect('register')

        if User.objects.filter(username=username).exists():
            messages.warning(request, "Username already exists!")
            return redirect('register')

        if User.objects.filter(email=email).exists():
            messages.warning(request, "Email already exists!")
            return redirect('register')

        User.objects.create_user(
            first_name=first_name,
            email=email,
            username=username,
            password=password
        )

        messages.success(request, "Registration successful! Please login.")
        return redirect('my_login')

    return render(request, 'register.html')



def admin_dashboard(request):
    all_internships = Internship.objects.all()
    return render(request, 'admin_dashboard.html',{'all_internships': all_internships})




#---------------------intern-ship-------------------------

def add_internship(request):

    if request.method == "POST":

        Internship.objects.create(
            title=request.POST.get("title"),
            company_name=request.POST.get("company_name"),
            image=request.FILES.get("image"),
            qualification=request.POST.get("qualification"),
            location=request.POST.get("location"),
            stipend=request.POST.get("stipend"),
            skills_required=request.POST.get("skills_required"),
            description=request.POST.get("description"),
            application_deadline=request.POST.get("application_deadline")
        )
        return redirect("admin_dashboard")

    return render(request, 'add_internship.html')



def view_internship(request, id):
    internship = Internship.objects.get(id=id)
    if request.method == "POST":

        internship.title = request.POST.get("title")
        internship.company_name = request.POST.get("company_name")
        internship.qualification = request.POST.get("qualification")
        internship.location = request.POST.get("location")
        internship.stipend = request.POST.get("stipend")
        internship.skills_required = request.POST.get("skills_required")
        internship.description = request.POST.get("description")
        internship.application_deadline = request.POST.get("application_deadline")

        if request.FILES.get("image"):
            internship.image = request.FILES.get("image")

        internship.save()

        messages.success(
            request,
            "Internship updated successfully."
        )

        return redirect("admin_dashboard")

    return render(request,'view_internship.html',{'internship': internship})



def delete_internship(request, id):
    internship = Internship.objects.get(id=id)
    internship.delete()
    messages.success(request, "Internship deleted!")
    return redirect("admin_dashboard")


##----------------------------user-portion--------------------------
def user_dashboard(request):
    all_internship=Internship.objects.all()
    return render(request, 'user_dashboard.html',{'all_internship': all_internship})



def internship_details(request, id):
    internship = Internship.objects.get(id=id)

    return render(request,"internship_details.html",{"internship": internship})
