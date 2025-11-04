# mainapp/views.py

# mainapp/views.py

from django.shortcuts import render, redirect
from django.contrib.auth import login, logout, authenticate
from django.contrib.auth.forms import AuthenticationForm
from django.contrib import messages
from django.http import HttpResponse
from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator, EmptyPage, PageNotAnInteger
from django.db.models import Q
from .forms import UserRegisterForm, ReportPetForm  # type: ignore
from .models import Pet, Request
# Import the existing home and about views
# from .models import ... # (No model imports needed here)

# Existing views:
def home(request):
    return render(request, 'home.html')

def about(request):
    return render(request, 'about.html')
# --------------------

def register_request(request):
    if request.method == "POST":
        form = UserRegisterForm(request.POST)
        if form.is_valid():
            user = form.save() # Saves the user and hashes the password automatically
            # The signal (in profile.py) automatically creates the profile here
            
            login(request, user) # Log the user in immediately
            messages.success(request, "Registration successful. Welcome!")
            return redirect("home") # Redirect to the homepage
        
        # If form is invalid, display error messages
        messages.error(request, "Unsuccessful registration. Invalid information.")
    
    form = UserRegisterForm()
    return render(request, "register.html", {"form": form})

def login_request(request):
    if request.method == "POST":
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            
            # Authenticate user credentials
            user = authenticate(username=username, password=password)
            
            if user is not None:
                login(request, user) # Create the session
                messages.info(request, f"You are now logged in as {username}.")
                return redirect("home")
            else:
                messages.error(request, "Invalid username or password.")
        else:
            messages.error(request, "Invalid username or password.")
            
    form = AuthenticationForm()
    return render(request, "login.html", {"form": form})

def logout_request(request):
    logout(request) # Clears the session data
    messages.info(request, "You have successfully logged out.")
    return redirect("home")


@login_required
def report_pet(request):
    """Handle reporting a pet (lost/found/claim) including optional image upload.

    Creates a Pet and a Request object linked to the logged-in user.
    """
    if request.method == 'POST':
        form = ReportPetForm(request.POST, request.FILES)
        if form.is_valid():
            cd = form.cleaned_data
            # Map request_type to pet status
            req_type = cd.get('request_type')
            if req_type == 'FOUND':
                pet_status = 'FOUND'
            elif req_type == 'CLAIM':
                pet_status = 'ADOPTED'
            else:
                pet_status = 'LOST'

            # Create Pet instance
            pet = Pet(
                pet_type=cd.get('pet_type'),
                breed=cd.get('breed'),
                color=cd.get('color') or '',
                location=cd.get('location'),
                description=cd.get('description') or '',
                status=pet_status,
            )

            # Handle image if provided
            image = form.cleaned_data.get('image')
            if image:
                pet.image = image
            else:
                # leave as empty string so existing code that expects a string works
                try:
                    pet.image = ''
                except Exception:
                    pass

            pet.save()

            # Create Request linked to the user
            Request.objects.create(
                reporter=request.user,
                pet=pet,
                request_type=req_type,
                details=cd.get('description') or ''
            )

            messages.success(request, 'Report submitted — thank you.')
            return redirect('rescue_adopted')
        else:
            messages.error(request, 'Please correct the errors below.')
    else:
        form = ReportPetForm()

    return render(request, 'report.html', {'form': form})


def rescue_adopted(request):
    """List pets with status FOUND or ADOPTED."""
    pets = Pet.objects.filter(status__in=['FOUND', 'ADOPTED']).order_by('-created_at')
    return render(request, 'adopted.html', {'pets': pets})

def search(request):
    """Search pets by q across pet_type, breed, color, location, description.

    Supports GET params:
    - q: query string
    - page: page number
    """
    query = request.GET.get('q', '').strip()
    pets_qs = Pet.objects.all().order_by('-created_at')

    if query:
        pets_qs = pets_qs.filter(
            Q(pet_type__icontains=query) |
            Q(breed__icontains=query) |
            Q(color__icontains=query) |
            Q(location__icontains=query) |
            Q(description__icontains=query)
        )

    # Pagination
    page = request.GET.get('page', 1)
    paginator = Paginator(pets_qs, 9)  # 9 per page
    try:
        pets_page = paginator.page(page)
    except PageNotAnInteger:
        pets_page = paginator.page(1)
    except EmptyPage:
        pets_page = paginator.page(paginator.num_pages)

    return render(request, 'search.html', {'pets': pets_page, 'query': query})