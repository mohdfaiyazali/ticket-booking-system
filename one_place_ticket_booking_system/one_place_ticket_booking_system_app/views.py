from django.shortcuts import render, redirect

from .forms import *
from .models import *
from django.contrib import messages
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy


def index(request):
    return render(request, "index.html", {})


def about(request):
    return render(request, "about.html", {})


def contact(request):
    if request.method == "POST":
        form = ContactForm(request.POST)
        if form.is_valid():
            form.save()
            return render(request, "contact.html", {"msg": "Successfully Sent"})
        return render(request, "contact.html", {})
    return render(request, "contact.html", {})


def view_contact(request):
    contacts = Contact.objects.all()
    return render(request, 'view_contact.html', {"contacts": contacts})


def admin_home(request):
    return render(request, "admin_home.html", {})


def is_login(request):
    if request.session.__contains__('email'):
        return True
    else:
        return False


def admin_login(request):
    if request.method == "POST":
        email = request.POST["email"]
        password = request.POST["password"]
        log = Admin.objects.filter(email=email, password=password)
        try:
            if log.exists():
                request.session["email"] = email
                return render(request, "admin_home.html", {})
            return render(request, "admin_login.html", {"msg": "Invalid Email or Passwords"})
        except Exception as e:
            print(e)
            return render(request, "admin_login.html", {})
    return render(request, "admin_login.html", {})


def admin_logout(request):
    request.session.flush()
    return redirect("admin_login")


def admin_change_password(request):
    email = request.session["email"]
    if is_login(request):
        if request.method == "POST":
            password = request.POST["old_password"]
            new_password = request.POST["new_password"]
            if password == new_password:
                return render(request, "admin_change_password.html",
                              {"msg": "Your Old and New Passwords Are Same", "email": email})
            try:
                users = Admin.objects.get(email=email, password=password)
                users.password = new_password
                users.save()
                messages.success(request, 'Successfully Password Changed')
                return redirect("/admin_login")
            except Exception as e:
                print(e)
                return render(request, "admin_change_password.html", {"msg": "Invalid Credentials", "email": email})
        return render(request, "admin_change_password.html", {"email": email})
    else:
        return render(request, "admin_login.html", {"email": email})


def add_notification_admin(request):
    if request.method == "POST":
        form = NotificationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("/view_notifications_admin")
        return render(request, "add_notification_admin.html", {})
    return render(request, "add_notification_admin.html", {})


def view_notifications_admin(request):
    notification = Notifications.objects.all()
    return render(request, 'view_notifications_admin.html', {"notification": notification})


def delete_notifications(request, id):
    notification = Notifications.objects.get(id=id)
    notification.delete()
    return redirect("/view_notifications_admin")


class StudentListView(ListView):
    model = Student
    template_name = 'students/student_list.html'


class StudentDetailView(DetailView):
    model = Student
    template_name = 'students/student_detail.html'


class StudentCreateView(CreateView):
    model = Student
    fields = ['student_name', 'place_of_birth', 'mother_tongue', 'date_of_birth', 'aadhar_no']
    template_name = 'students/student_form.html'
    success_url = reverse_lazy('student_list')


class StudentUpdateView(UpdateView):
    model = Student
    fields = ['student_name', 'place_of_birth', 'mother_tongue', 'date_of_birth', 'aadhar_no']
    template_name = 'students/student_form.html'
    success_url = reverse_lazy('student_list')


class StudentDeleteView(DeleteView):
    model = Student
    template_name = 'students/student_confirm_delete.html'
    success_url = reverse_lazy('student_list')
