from django.contrib.auth import authenticate, login, logout
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from branches.models import Branch, Document
from .models import User

def login_view(request):
    if request.method == 'POST':
        username = request.POST.get('username')
        password = request.POST.get('password')
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            if user.role == 'admin':
                return redirect('admin_dashboard')
            else:
                return redirect('branch_dashboard')
        else:
            return render(request, 'login_page.html', {'error': 'Invalid username or password'})

    return render(request, 'login_page.html')


@login_required
def admin_dashboard(request):
    branches = Branch.objects.all()
    return render(request, 'admin/admin_dashboard.html', {'branches': branches})


@login_required
def branch_dashboard(request):
    branch = request.user.branch
    return render(request, 'branches/branch_dashboard.html', {'branch': branch})

@login_required
def branch_category(request, category):
    branch = request.user.branch

    if request.method == 'POST':
        title = request.POST.get('title')
        file = request.FILES.get('file')
        loan_type = request.POST.get('loan_type') if category == 'loan' else None

        if title and file:
            Document.objects.create(
                branch=branch,
                category=category,
                loan_type=loan_type,
                title=title,
                file=file,
                uploaded_by=request.user
            )
            return redirect('branch_category', category=category)

    documents = Document.objects.filter(branch=branch, category=category)
    return render(request, 'branches/branch_category.html', {
        'branch': branch,
        'category': category,
        'documents': documents
    })

@login_required
def add_branch(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        branch_code = request.POST.get('branch_code')
        address = request.POST.get('address')
        city = request.POST.get('city')
        state = request.POST.get('state')
        phone = request.POST.get('phone')
        manager_name = request.POST.get('manager_name')
        email = request.POST.get('email')

        username = request.POST.get('username')
        password = request.POST.get('password')

        branch = Branch.objects.create(
            name=name,
            branch_code=branch_code,
            address=address,
            city=city,
            state=state,
            phone=phone,
            manager_name=manager_name,
            email=email
        )

        User.objects.create_user(
            username=username,
            password=password,
            email=email,
            role='branch',
            branch=branch
        )

        return redirect('admin_dashboard')

    return render(request, 'admin/add_branch.html')

def logout_view(request):
    logout(request)
    return redirect('login')