




# Create your views here.
from django.contrib import auth, messages
from django.contrib.auth import logout
from django.contrib.auth.models import User
from django.shortcuts import render, redirect

from Lms_management.forms import borrowerform, bookingform, contactform
from Lms_management.models import Book, Loan, Review


def base(request):
    return render(request,'base.html')

def Index(request):
    return render(request,"index.html")

def page(request):
    return render(request,"page1.html")

def about(request):
    return render(request,"about.html")



def bookfunction(request):
    b1=Book.objects.all()
    dict1={'doct':b1}
    return render(request,'book_detail.html',dict1)

def borrowerpage(request):
    form = borrowerform()
    dict2 = {'myform':form}
    if request.method == 'POST':
        form = borrowerform(request.POST)
        if form.is_valid():
            form.save()
    return render(request,'borrower.html',dict2)

# def loan_list(request):
#     loans = Loan.objects.all()
#     return render(request, 'loan.html', {'loans': loans})


def loan_list(request):
    loans = Loan.objects.all()  # Fetch all loan objects from the database

    return render(request, 'loan.html', {'loans': loans})

def review_list(request):
    reviews = Review.objects.all()
    return render(request, 'review.html', {'reviews': reviews})

def contact(request):
    return render(request,'contact.html')

def loginfun(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']

        user = auth.authenticate(username=username, password=password)
        if user is not None:
            auth.login(request, user)
            return redirect('index')  # Redirect to the home page
        else:
            messages.info(request, 'Invalid username or password')
            return redirect('login')
    return render(request, 'login.html')


def registerfunction(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        firstname = request.POST.get('firstname')
        lastname = request.POST.get('lastname')
        email = request.POST.get('email')
        password = request.POST.get('password')
        cpassword = request.POST.get('cpassword')

        if password != cpassword:
            messages.error(request, "Passwords do not match")
            return redirect('sign')  # Redirect back to the registration page

        # Check if username already exists
        if User.objects.filter(username=username).exists():
            messages.error(request, "Username is already taken")
            return redirect('sign')  # Redirect back to the registration page

        # Create the user
        user = User.objects.create_user(
            username=username,
            first_name=firstname,
            last_name=lastname,
            email=email,
            password=password
        )
        user.save()
        messages.success(request, "Account created successfully")
        return redirect('log')  # Redirect to the login page after successful registration
    return render(request, 'signup.html')


def logout_view(request):
    logout(request)
    return render(request, 'logout.html')  # Render the logout template


def bookingpage(request):
    form = bookingform()
    dict2 = {'myform':form}
    if request.method == 'POST':
        form = bookingform(request.POST)
        if form.is_valid():
            form.save()
    return render(request,'booking.html',dict2)

def contactpage(request):
    form = contactform()
    dict1 = {'myform':form}
    if request.method == 'POST':
        form = contactform(request.POST)
        if form.is_valid():
            form.save()
    return render(request,'contact.html',dict1)

