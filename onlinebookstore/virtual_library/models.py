from django.db import models
from django.db import models
from django.contrib.auth.models import User
from django.db import models

class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=200)
    price = models.IntegerField()

    # ✅ ADD THIS
    image = models.ImageField(upload_to='books/', null=True, blank=True)

    def __str__(self):
        return self.title


class Cart(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    quantity = models.IntegerField(default=1)

import uuid

class Order(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    quantity = models.IntegerField()

    name = models.CharField(max_length=100,null=True,blank=True)
    address = models.TextField(null=True,blank=True)
    phone = models.CharField(max_length=15,null=True,blank=True)

    # ✅ NEW FIELD
    order_id = models.UUIDField(default=uuid.uuid4, editable=False)

    def __str__(self):
        return str(self.order_id)
    
    


class Order(models.Model):

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Shipped', 'Shipped'),
        ('Delivered', 'Delivered'),
    ]

    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    book = models.ForeignKey(Book, on_delete=models.CASCADE)
    quantity = models.IntegerField()

    name = models.CharField(max_length=100,null=True,blank=True)
    address = models.TextField(null=True,blank=True)
    phone = models.CharField(max_length=15,null=True,blank=True)

    order_id = models.UUIDField(default=uuid.uuid4, editable=False)

    # ✅ NEW FIELD
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='Pending')
    
   


class Review(models.Model):
    book = models.ForeignKey('Book', on_delete=models.CASCADE, related_name='reviews')
    user = models.ForeignKey(User, on_delete=models.CASCADE)

    rating = models.IntegerField()
    comment = models.TextField()

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.book.title}"

