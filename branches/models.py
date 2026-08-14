from django.db import models
from django.conf import settings


class Branch(models.Model):
    name = models.CharField(max_length=100)
    branch_code = models.CharField(max_length=20, unique=True)
    address = models.TextField()
    city = models.CharField(max_length=50)
    state = models.CharField(max_length=50)
    phone = models.CharField(max_length=15)
    manager_name = models.CharField(max_length=100, blank=True)
    email = models.EmailField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} ({self.branch_code})"


class Document(models.Model):
    CATEGORY_CHOICES = (
        ('loan', 'Loan'),
        ('chitty', 'Chitty'),
        ('others', 'Others'),
    )

    LOAN_TYPE_CHOICES = (
        ('personal', 'Personal Loan'),
        ('business', 'Business Loan'),
        ('mahila', 'Mahila Loan'),
    )

    branch = models.ForeignKey(Branch, on_delete=models.CASCADE, related_name='documents')
    category = models.CharField(max_length=20, choices=CATEGORY_CHOICES)
    loan_type = models.CharField(max_length=20, choices=LOAN_TYPE_CHOICES, blank=True, null=True)
    title = models.CharField(max_length=150)
    file = models.FileField(upload_to='branch_documents/%Y/%m/')
    uploaded_by = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.SET_NULL, null=True)
    uploaded_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.title} - {self.branch.name} ({self.category})"

    class Meta:
        ordering = ['-uploaded_at']