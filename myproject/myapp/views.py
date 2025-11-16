from django.shortcuts import render,redirect
from .forms import ContactForm, LoginForm
from .sqlcon import *
from .sqlqr import *
from django.conf import settings
from django.contrib.auth import authenticate, login
from django.contrib import messages

def Error_displaying(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        password = request.POST.get('password')
        user = authenticate(request, username=email, password=password)
        
        if user is not None:
            login(request, user)
            return redirect('success')  # Redirect to a success page or dashboard
        else:
            messages.error(request, 'Invalid credentials')
            return render(request, 'login.html')

    return render(request, 'login.html')




def home_view(request):
    return render(request, 'myapp/home.html')

def contact_view(request):
    if request.method == 'POST':
        form = ContactForm(request.POST)
        if form.is_valid():
            contact = form.save(commit=False)
            name = contact.name
            course = contact.course
            contactno = contact.contactno
            email = contact.email
            address = contact.address
            pwd = contact.pwd 
            

            # Ensure database is initialized
            connect_db()
            initialize_db()

            # Insert data into the database
            insert_data(name,course, contactno, email, address, pwd) 

            # Redirect to a success page after successful submission
            return render(request, 'myapp/success.html')
    else:
        form = ContactForm()

    return render(request, 'myapp/contact.html', {'form': form})

    
def success_view(request):
    return render(request, 'myapp/success.html')


def login_view(request):
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            email = form.cleaned_data['email']
            password = form.cleaned_data['password']
            
            # Generate QR code based on the entered data
            qr_image_filename = generate_QR(email, password)
            if qr_image_filename:
                qr_image_url = f"{settings.MEDIA_URL}{qr_image_filename}"
            else:
                qr_image_url = None  # Handle the case where QR code generation fails
            
            # Send email with the QR code
            send_email(email, password)
            
            # Return a response indicating success or display the QR code
            return render(request, 'myapp/success2.html', {'qr_image_url': qr_image_url})
    else:
        form = LoginForm()

    return render(request, 'myapp/login.html', {'form': form})


def success2_view(request):
    return render(request, 'myapp/success2.html')



