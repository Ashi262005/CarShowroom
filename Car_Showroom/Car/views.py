from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.contrib.auth import login
from django.contrib.auth.decorators import login_required
from django.contrib.admin.views.decorators import staff_member_required
from django.core.paginator import Paginator
from django.db.models import Q
from django.http import JsonResponse
from django.views.decorators.http import require_http_methods
from django.utils import timezone
from .models import Car, Inquiry
from .forms import CarForm, InquiryForm, SignUpForm, CarSearchForm

def home(request):
    form = CarSearchForm(request.GET)
    cars = Car.objects.filter(is_available=True)
    
    if form.is_valid():
        query = form.cleaned_data.get('query')
        brand = form.cleaned_data.get('brand')
        min_price = form.cleaned_data.get('min_price')
        max_price = form.cleaned_data.get('max_price')
        
        if query:
            cars = cars.filter(
                Q(brand__icontains=query) | 
                Q(name__icontains=query) |
                Q(model__icontains=query)
            )
        if brand:
            cars = cars.filter(brand=brand)
        if min_price:
            cars = cars.filter(price__gte=min_price)
        if max_price:
            cars = cars.filter(price__lte=max_price)
    
    # Pagination
    paginator = Paginator(cars, 9)  # 9 cars per page
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'form': form,
        'total_cars': cars.count(),
    }
    return render(request, 'home.html', context)

@staff_member_required
def admin_dashboard(request):
    cars = Car.objects.all().order_by('-created_at')
    inquiries = Inquiry.objects.filter(status='pending').order_by('-created_at')[:5]
    
    # Pagination for cars
    paginator = Paginator(cars, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'recent_inquiries': inquiries,
        'total_cars': cars.count(),
        'pending_inquiries': inquiries.count(),
    }
    return render(request, 'admin.html', context)

def car_detail(request, car_id):
    car = get_object_or_404(Car, id=car_id)
    
    if request.method == 'POST':
        form = InquiryForm(request.POST)
        if form.is_valid():
            inquiry = form.save(commit=False)
            inquiry.car = car
            if request.user.is_authenticated:
                inquiry.user = request.user
            inquiry.save()
            messages.success(request, 'Your inquiry has been submitted successfully!')
            return redirect('inquiry_success', car_id=car.id)
    else:
        initial = {}
        if request.user.is_authenticated:
            initial = {
                'name': request.user.get_full_name() or request.user.username,
                'email': request.user.email
            }
        form = InquiryForm(initial=initial)
    
    # Related cars
    related_cars = Car.objects.filter(
        brand=car.brand, is_available=True
    ).exclude(id=car.id)[:3]
    
    context = {
        'car': car,
        'form': form,
        'related_cars': related_cars,
    }
    return render(request, 'car_detail.html', context)

def inquiry_success(request, car_id):
    car = get_object_or_404(Car, id=car_id)
    return render(request, 'inquiry_success.html', {'car': car})

def signup_view(request):
    if request.user.is_authenticated:
        return redirect('home')
        
    if request.method == 'POST':
        form = SignUpForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, f'Welcome {user.username}! Your account has been created.')
            return redirect('home')
    else:
        form = SignUpForm()
    return render(request, 'signup.html', {'form': form})

@staff_member_required
def add_car(request):
    if request.method == 'POST':
        form = CarForm(request.POST, request.FILES)
        if form.is_valid():
            car = form.save()
            messages.success(request, f'{car.name} has been added successfully!')
            return redirect('admin_dashboard')
    else:
        form = CarForm()
    return render(request, 'edit_car.html', {'form': form, 'title': 'Add New Car'})

@staff_member_required
def edit_car(request, car_id):
    car = get_object_or_404(Car, id=car_id)
    if request.method == 'POST':
        form = CarForm(request.POST, request.FILES, instance=car)
        if form.is_valid():
            form.save()
            messages.success(request, f'{car.name} has been updated successfully!')
            return redirect('car_detail', car_id=car.id)
    else:
        form = CarForm(instance=car)
    return render(request, 'edit_car.html', {'form': form, 'car': car, 'title': 'Edit Car'})

@staff_member_required
@require_http_methods(["GET", "POST"])
def delete_car(request, car_id):
    car = get_object_or_404(Car, id=car_id)
    if request.method == 'POST':
        car_name = car.name
        car.delete()
        messages.success(request, f'{car_name} has been deleted successfully!')
        return redirect('admin_dashboard')
    return render(request, 'confirm_delete.html', {'car': car})

@staff_member_required
def inquiries_list(request):
    inquiries = Inquiry.objects.all().order_by('-created_at')
    
    # Filter by status
    status = request.GET.get('status')
    if status:
        inquiries = inquiries.filter(status=status)
    
    # Pagination
    paginator = Paginator(inquiries, 20)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    
    context = {
        'page_obj': page_obj,
        'current_status': status,
        'status_choices': Inquiry.STATUS_CHOICES,
    }
    return render(request, 'inquiries_list.html', context)

@staff_member_required
def update_inquiry_status(request, inquiry_id):
    if request.method == 'POST':
        inquiry = get_object_or_404(Inquiry, id=inquiry_id)
        new_status = request.POST.get('status')
        if new_status in dict(Inquiry.STATUS_CHOICES):
            inquiry.status = new_status
            if new_status == 'responded':
                inquiry.responded_at = timezone.now()
            inquiry.save()
            return JsonResponse({'success': True})
    return JsonResponse({'success': False})

def test_static(request):
    return render(request, 'test_static.html')

def debug_static(request):
    from django.conf import settings
    context = {
        'STATIC_URL': settings.STATIC_URL,
    }
    return render(request, 'debug.html', context)

def debug_static(request):
    from django.conf import settings
    context = {
        'STATIC_URL': settings.STATIC_URL,
        'STATIC_ROOT': settings.STATIC_ROOT,
        'STATICFILES_DIRS': settings.STATICFILES_DIRS,
    }
    return render(request, 'debug.html', context)