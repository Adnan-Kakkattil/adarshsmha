from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from datetime import timedelta
from .models import Branch, Document


@login_required
def branch_detail(request, branch_id):
    branch = get_object_or_404(Branch, id=branch_id)

    personal_loans = Document.objects.filter(branch=branch, category='loan', loan_type='personal')
    business_loans = Document.objects.filter(branch=branch, category='loan', loan_type='business')
    mahila_loans = Document.objects.filter(branch=branch, category='loan', loan_type='mahila')
    chitty_documents = Document.objects.filter(branch=branch, category='chitty')
    other_documents = Document.objects.filter(branch=branch, category='others')

    all_documents = Document.objects.filter(branch=branch).order_by('-uploaded_at')
    today = timezone.localdate()
    yesterday = today - timedelta(days=1)

    grouped_documents = {}
    for doc in all_documents:
        doc_date = timezone.localtime(doc.uploaded_at).date()
        if doc_date == today:
            label = 'Today'
        elif doc_date == yesterday:
            label = 'Yesterday'
        else:
            label = doc_date.strftime('%d %b %Y')
        grouped_documents.setdefault(label, []).append(doc)

    return render(request, 'admin/branch_detail.html', {
        'branch': branch,
        'personal_loans': personal_loans,
        'business_loans': business_loans,
        'mahila_loans': mahila_loans,
        'chitty_documents': chitty_documents,
        'other_documents': other_documents,
        'grouped_documents': grouped_documents,
    })


@login_required
def edit_branch(request, branch_id):
    branch = get_object_or_404(Branch, id=branch_id)

    if request.method == 'POST':
        branch.name = request.POST.get('name')
        branch.branch_code = request.POST.get('branch_code')
        branch.address = request.POST.get('address')
        branch.city = request.POST.get('city')
        branch.state = request.POST.get('state')
        branch.phone = request.POST.get('phone')
        branch.manager_name = request.POST.get('manager_name')
        branch.email = request.POST.get('email')
        branch.save()
        return redirect('branch_detail', branch_id=branch.id)

    return render(request, 'admin/edit_branch.html', {'branch': branch})