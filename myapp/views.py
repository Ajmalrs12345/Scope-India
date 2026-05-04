from turtle import st

from django.contrib import messages

from django.core.exceptions import MultipleObjectsReturned
from django.shortcuts import render

from myapp.models import Student
from myproject import settings

# Create your views here.
def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')

from django.shortcuts import render
from django.core.mail import send_mail
from .forms import ContactForm

def contact(request):
    message_status = None

    if request.method == "POST":
        form = ContactForm(request.POST)

        if form.is_valid():
            data = form.cleaned_data

            try:
                send_mail(
                    data['subject'],
                    f"Message from {data['name']} ({data['email']}):\n\n{data['message']}",
                    data['email'],
                    [settings.EMAIL_HOST_USER],
                    fail_silently=False,
                )

                form.save()
                message_status = "success"

            except Exception:
                message_status = "error"

    else:
        form = ContactForm()

    return render(request, 'contact.html', {
        'form': form,
        'status': message_status
    })


def registration(request):
    if request.method == 'POST':
        first_name = request.POST.get('first_name')
        last_name = request.POST.get('last_name')
        gender = request.POST.get('gender')
        dob = request.POST.get('dob')
        email = request.POST.get('email')
        phone = request.POST.get('phone')

        country = request.POST.get('country')
        state = request.POST.get('state')
        city = request.POST.get('city')

        hobbies = request.POST.getlist('hobbies')
        hobbies_str = ",".join(hobbies)

        avatar = request.FILES.get('avatar')

        # ❌ If email exists → show error on same page
        if Student.objects.filter(email=email).exists():
            messages.error(request, "Email already exists. please login.")
            return redirect('login')
        
            # messages.error(request, "Email already registered!")
            # return render(request, 'registration.html')


        # ✅ Save user
        Student.objects.create(
            first_name=first_name,
            last_name=last_name,
            gender=gender,
            dob=dob,
            email=email,
            phone=phone,
            country=country,
            state=state,
            city=city,
            hobbies=hobbies_str,
            avatar=avatar
        )

        messages.success(request, "Registration successful! Please login.")
        return redirect('login')

    return render(request, 'registration.html')


def login_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')

        try:
            user = Student.objects.get(email=email)
        except Student.DoesNotExist:
            messages.error(request, "Email not registered!")
            return redirect('login')

        # ❌ simple check (for now)
        if user.password != password:
            messages.error(request, "Invalid password!")
            return redirect('login')

        # ✅ login success
        request.session['user_id'] = user.id
        messages.success(request, "Login successful!")
        return redirect('dashboard')

    return render(request, 'login.html')



import random
from django.shortcuts import render, redirect
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .models import Course, Student

def first_time_login(request):
    if request.method == 'POST':
        email = request.POST.get('email')

        try:
            user = Student.objects.get(email=email)
        except Student.DoesNotExist:
            messages.error(request, "Email not registered!")
            return redirect('first_time_login')

        otp = str(random.randint(1000, 9999))
        user.otp = otp
        user.save()

        request.session['email'] = email

        send_mail(
            'Your OTP Code',
            f'Your OTP is {otp}',
            settings.EMAIL_HOST_USER,
            [email],
            fail_silently=False,
        )
        messages.success(request, "OTP sent to your email successfully!")
        return redirect('verify_otp')

    return render(request, 'first_time_login.html')

def verify_otp(request):
    if request.method == 'POST':
        entered_otp = request.POST.get('otp')
        email = request.session.get('email')

        if not email:
            messages.error(request, "Session expired. Please try again.")
            return redirect('login')

        user = Student.objects.get(email=email)

        # ❌ Wrong OTP
        if entered_otp != user.otp:
            messages.error(request, "Invalid OTP. Please try again.")
            return redirect('verify_otp')

        # ✅ Correct OTP
        user.is_verified = True
        user.save()
        messages.success(request, "OTP verified successfully!")
        return redirect('set_password')

    return render(request, 'verify_otp.html')

def set_password(request):
    if request.method == 'POST':
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        email = request.session.get('email')

        if not email:
            return redirect('login')

        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect('set_password')

        user = Student.objects.get(email=email)
        user.password = password
        user.is_temp_password = False
        user.otp = None
        user.save()

        messages.success(request, "Password set successfully! Please login.")
        return redirect('login')

    return render(request, 'set_password.html')



def forgot_password(request):
    if request.method == 'POST':
        email = request.POST.get('email')

        try:
            user = Student.objects.get(email=email)
        except Student.DoesNotExist:
            messages.error(request, "Email not registered!")
            return redirect('forgot_password')

        otp = str(random.randint(1000, 9999))
        user.otp = otp
        user.save()

        request.session['email'] = email

        send_mail(
            'Password Reset OTP',
            f'Your OTP is {otp}',
            settings.EMAIL_HOST_USER,
            [email],
            fail_silently=False,
        )

        messages.success(request, "OTP sent to your email!")
        return redirect('forgot_verify_otp')

    return render(request, 'forgot_password.html')

def forgot_verify_otp(request):
    if request.method == 'POST':
        entered_otp = request.POST.get('otp')
        email = request.session.get('email')

        if not email:
            messages.error(request, "Session expired. Please try again.")
            return redirect('forgot_password')

        user = Student.objects.get(email=email)

        # ❌ Wrong OTP
        if entered_otp != user.otp:
            messages.error(request, "Invalid OTP. Please try again.")
            return redirect('forgot_verify_otp')

        # ✅ Correct OTP
        user.is_verified = True
        user.save()
        messages.success(request, "OTP verified successfully!")
        return redirect('forgot_set_password')

    return render(request, 'forgot_verify_otp.html')

def forgot_set_password(request):
    if request.method == 'POST':
        password = request.POST.get('password')
        confirm_password = request.POST.get('confirm_password')

        email = request.session.get('email')

        if not email:
            return redirect('forgot_password')

        if password != confirm_password:
            messages.error(request, "Passwords do not match")
            return redirect('forgot_set_password')

        user = Student.objects.get(email=email)
        user.password = password
        user.is_temp_password = False
        user.otp = None
        user.save()

        messages.success(request, "Password set successfully! Please login.")
        return redirect('login')

    return render(request, 'forgot_set_password.html')

def dashboard(request):
    user_id = request.session.get('user_id')

    if not user_id:
        return redirect('login')

    user = Student.objects.get(id=user_id)
    total_courses = Course.objects.count()

    return render(request, 'dashboard.html',
         {'user': user,
          'total_courses': total_courses
    })


def search_courses(request):
    query = request.GET.get('q')
    
    if query:
        courses = Course.objects.filter(name__icontains=query)
    else:
        courses = Course.objects.all()

    return render(request, 'search_courses.html', {'courses': courses})



def enroll_course(request, course_id):
    user_id = request.session.get('user_id')
    student = Student.objects.get(id=user_id)

    course = Course.objects.get(id=course_id)
    student.courses.add(course)

    messages.success(request, "Successfully enrolled!")
    return redirect('search_courses')



def my_courses(request):
    user_id = request.session.get('user_id')
    student = Student.objects.get(id=user_id)

    courses = student.courses.all()

    return render(request, 'my_courses.html', {
        'courses': courses,
        'user': student   
    })



def profile(request):
    user_id = request.session.get('user_id')
    student = Student.objects.get(id=user_id)

    if request.method == 'POST':
        student.first_name = request.POST.get('first_name')
        student.last_name = request.POST.get('last_name')
        student.phone = request.POST.get('phone')
        student.save()

        messages.success(request, "Profile updated!")

    return render(request, 'profile.html', {'user': student})



def change_password(request):
    user_id = request.session.get('user_id')
    student = Student.objects.get(id=user_id)

    if request.method == 'POST':
        old = request.POST.get('old_password')
        new = request.POST.get('new_password')

        if student.password != old:
            messages.error(request, "Wrong current password")
            return redirect('change_password')

        student.password = new
        student.save()

        request.session.flush()  # 🔥 auto logout
        messages.success(request, "Password changed. Login again.")

        return redirect('login')

    return render(request, 'change_password.html')



def logout_view(request):
    request.session.flush()
    messages.success(request, "Logged out successfully!")
    return redirect('home')


def profile(request):
    user_id = request.session.get('user_id')

    if not user_id:
        return redirect('login')

    user = Student.objects.get(id=user_id)

    if request.method == 'POST':
        user.first_name = request.POST.get('first_name')
        user.last_name = request.POST.get('last_name')
        user.phone = request.POST.get('phone')
        user.country = request.POST.get('country')
        user.state = request.POST.get('state')
        user.city = request.POST.get('city')
        user.gender = request.POST.get('gender')
        user.hobbies = request.POST.get('hobbies')
        user.dob = request.POST.get('dob')

        if request.FILES.get('avatar'):
            user.avatar = request.FILES.get('avatar')

        user.save()

        messages.success(request, "Profile updated successfully!")

    return render(request, 'profile.html', {'user': user})


def change_password(request):
    user_id = request.session.get('user_id')

    if not user_id:
        return redirect('login')

    user = Student.objects.get(id=user_id)

    if request.method == 'POST':
        old = request.POST.get('old_password')
        new = request.POST.get('new_password')
        confirm = request.POST.get('confirm_password')

        if user.password != old:
            messages.error(request, "Current password is incorrect")
            return redirect('change_password')

        if new != confirm:
            messages.error(request, "Passwords do not match")
            return redirect('change_password')

        user.password = new
        user.save()

        request.session.flush()
        messages.success(request, "Password changed successfully. Please login again.")
        return redirect('login')

    # IMPORTANT: pass user here
    return render(request, 'change_password.html', {'user': user})


def search_courses(request):   # you can rename later if you want
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('login')

    user = Student.objects.get(id=user_id)
    courses = Course.objects.all()

    return render(request, 'search_courses.html', {
        'courses': courses,
        'user': user
    })


def enroll_course(request, course_id):
    user_id = request.session.get('user_id')
    user = Student.objects.get(id=user_id)

    course = Course.objects.get(id=course_id)

    if course in user.courses.all():
        messages.info(request, "Already enrolled")
    else:
        user.courses.add(course)
        messages.success(request, "Successfully enrolled!")

    return redirect('search_courses')



def remove_course(request, course_id):
    user_id = request.session.get('user_id')
    user = Student.objects.get(id=user_id)

    course = Course.objects.get(id=course_id)

    user.courses.remove(course)

    messages.success(request, "Course removed")

    return redirect('search_courses')
