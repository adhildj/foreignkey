from django.shortcuts import render, redirect
from .models import Course, Student

def home(request):
    return render(request, 'home.html')

def add_course(request):
    return render(request, 'add_course.html')

def add_course_db(request):
    if request.method == 'POST':
        c_name = request.POST.get('course_name')
        fee = request.POST.get('fee')
        course = Course(course_name=c_name, fee=fee)
        course.save()
        return redirect('show_details')
    return redirect('add_course')

def add_student(request):
    courses = Course.objects.all()
    return render(request, 'add_student.html', {'courses': courses})

def add_student_db(request):
    if request.method == 'POST':
        s_name = request.POST.get('student_name')
        s_email = request.POST.get('student_email')
        s_address = request.POST.get('student_address')
        s_age = request.POST.get('student_age')
        j_date = request.POST.get('joining_date')
        c_id = request.POST.get('course')
        course = Course.objects.get(id=c_id)
        student = Student(student_name=s_name, student_email=s_email, student_address=s_address, student_age=s_age, joining_date=j_date, course=course)
        student.save()
        return redirect('show_details')
    return redirect('add_student')

def show_details(request):
    students = Student.objects.all()
    return render(request, 'show_details.html', {'students': students})

def edit(request, id):
    student = Student.objects.get(id=id)
    courses = Course.objects.all()
    return render(request, 'edit_student.html', {'student': student, 'courses': courses})

def edit_db(request, id):
    if request.method == 'POST':
        student = Student.objects.get(id=id)
        student.student_name = request.POST.get('student_name')
        student.student_email = request.POST.get('student_email')
        student.student_address = request.POST.get('student_address')
        student.student_age = request.POST.get('student_age')
        student.joining_date = request.POST.get('joining_date')
        c_id = request.POST.get('course')
        student.course = Course.objects.get(id=c_id)
        student.save()
        return redirect('show_details')
    return redirect('edit', id=id)

def delete_student(request, id):
    student = Student.objects.get(id=id)
    student.delete()
    return redirect('show_details')

def reg(request):
    # This might be for a new student registration form matching the style?
    # For now, just return something or an empty template.
    return render(request, 'home.html')
