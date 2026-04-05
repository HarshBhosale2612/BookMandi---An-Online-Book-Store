from django.shortcuts import render
from django.contrib.auth.models import User
from django.contrib.auth import login
# Create your views here.
#VIews
from django.shortcuts import render, redirect ,get_object_or_404
from .models import Book, Cart, Order
from django.contrib.auth.decorators import login_required
from django.shortcuts import redirect
from django.contrib.auth import logout
from django.shortcuts import redirect
from django.db.models import Q
import uuid
from .models import Book, Review

from django.db.models import Avg
from .models import Book

def home(request):
    books = Book.objects.all()

    # ✅ Add average rating to each book
    for book in books:
        book.avg_rating = book.reviews.aggregate(avg=Avg('rating'))['avg'] or 0

    return render(request, 'home.html', {'books': books})

@login_required
def add_to_cart(request, book_id):
    book = Book.objects.get(id=book_id)
    cart_item, created = Cart.objects.get_or_create(user=request.user, book=book)

    if not created:
        cart_item.quantity += 1
        cart_item.save()

    return redirect('cart')


@login_required
def cart(request):
    items = Cart.objects.filter(user=request.user)

    total = sum(item.book.price * item.quantity for item in items)

    return render(request, 'cart.html', {
        'items': items,
        'total': total
    })


@login_required
def remove_from_cart(request, id):
    Cart.objects.get(id=id).delete()
    return redirect('cart')


@login_required
def place_order(request):
    items = Cart.objects.filter(user=request.user)

    for item in items:
        Order.objects.create(
            user=request.user,
            book=item.book,
            quantity=item.quantity
        )

    items.delete()
    return redirect('home')

from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login

def login_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)

            # 🔥 Redirect to next page (VERY IMPORTANT)
            next_url = request.GET.get('next')
            if next_url:
                return redirect(next_url)

            return redirect('home')
        else:
            return render(request, 'login.html', {'error': 'Invalid username or password'})

    return render(request, 'login.html')

def signup_view(request):
    if request.method == "POST":
        username = request.POST.get('username')
        email = request.POST.get('email')
        password = request.POST.get('password')

        # 🔴 Check if username already exists
        if User.objects.filter(username=username).exists():
            return render(request, 'signup.html', {'error': 'Username already exists'})

        # ✅ Create user
        user = User.objects.create_user(username=username, email=email, password=password)
        login(request, user)

        return redirect('home')

    return render(request, 'signup.html')

def all_books(request):
    books = Book.objects.all()
    return render(request, 'books.html', {'books': books})



def logout_view(request):
    logout(request)
    return redirect('home')

from django.contrib.auth.decorators import login_required

@login_required
def place_order(request):
    items = Cart.objects.filter(user=request.user)

    for item in items:
        Order.objects.create(
            user=request.user,
            book=item.book,
            quantity=item.quantity
        )

    items.delete()
    return redirect('home')

from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Cart, Order
from django.shortcuts import render, redirect
from django.contrib.auth.decorators import login_required
from .models import Cart, Order


from django.core.mail import send_mail
from django.conf import settings
@login_required
def place_order(request):
    items = Cart.objects.filter(user=request.user)

    if request.method == "POST":
        name = request.POST.get('name')
        address = request.POST.get('address')
        phone = request.POST.get('phone')

        import uuid
        order_id = uuid.uuid4()

        # ✅ 1. SAVE ORDERS
        for item in items:
            Order.objects.create(
                user=request.user,
                book=item.book,
                quantity=item.quantity,
                name=name,
                address=address,
                phone=phone,
                order_id=order_id
            )

        # ✅ 2. EMAIL TO USER (optional)
        send_mail(
            "Order Confirmation 📦",
            f"Your order {order_id} is placed successfully!",
            settings.EMAIL_HOST_USER,
            [request.user.email],
            fail_silently=True,
        )

        # ✅ 3. EMAIL TO ADMIN (ADD HERE 👇)
        try:
            subject = "New Order Received 📦"

            message = f"""
New Order Placed!

User: {request.user.username}
Email: {request.user.email}

Order ID: {order_id}

Items:
"""

            for item in items:
                message += f"- {item.book.title} (Qty: {item.quantity})\n"

            message += f"\nTotal Items: {items.count()}"

            send_mail(
                subject,
                message,
                settings.EMAIL_HOST_USER,
                [settings.ADMIN_EMAIL],
                fail_silently=True,
            )

        except:
            pass

        # ✅ 4. CLEAR CART
        items.delete()

        # ✅ 5. REDIRECT
        return redirect('order_success', order_id=order_id)

    return render(request, 'order.html', {'items': items})


def order_success(request, order_id):
    return render(request, 'order_success.html', {'order_id': order_id})


from .models import Cart

# ➕ Increase quantity
def increase_qty(request, id):
    item = get_object_or_404(Cart, id=id)
    item.quantity += 1
    item.save()
    return redirect('cart')


# ➖ Decrease quantity
def decrease_qty(request, id):
    item = get_object_or_404(Cart, id=id)

    if item.quantity > 1:
        item.quantity -= 1
        item.save()
    else:
        item.delete()

    return redirect('cart')


# ❌ Clear entire cart
def clear_cart(request):
    Cart.objects.filter(user=request.user).delete()
    return redirect('cart')

from django.contrib.auth.decorators import login_required

@login_required

def payment(request):
    if request.method == "POST":
        method = request.POST.get('payment')

        print("Selected method:", method)   # ✅ DEBUG

        if method == "cod":
            return redirect('place_order')

        elif method in ['card', 'upi']:
            return redirect('place_order')

        else:
            return redirect('payment')

    return render(request, 'payment.html')
    
from django.contrib.auth.decorators import login_required
from django.db.models import Q

@login_required
def order_history(request):
    query = request.GET.get('q')

    orders = Order.objects.filter(user=request.user)

    if query:
        orders = orders.filter(order_id__icontains=query)

    return render(request, 'order_history.html', {'orders': orders})

@login_required
def order_detail(request, order_id):
    orders = Order.objects.filter(order_id=order_id, user=request.user)

    return render(request, 'order_detail.html', {'orders': orders})

from .models import Book, Review
from django.contrib.auth.decorators import login_required

@login_required
def add_review(request, book_id):
    book = Book.objects.get(id=book_id)

    if request.method == "POST":
        rating = request.POST.get('rating')
        comment = request.POST.get('comment')

        Review.objects.create(
            book=book,
            user=request.user,
            rating=rating,
            comment=comment
        )

        return redirect('book_detail', book_id=book.id)
    
def book_detail(request, book_id):
    from .models import Book, Review

    book = Book.objects.get(id=book_id)
    reviews = book.reviews.all()

    avg_rating = 0
    if reviews:
        avg_rating = sum(r.rating for r in reviews) / len(reviews)

    return render(request, 'book_detail.html', {
        'book': book,
        'reviews': reviews,
        'avg_rating': avg_rating
    })
    
from django.http import HttpResponse
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet
from .models import Order

def generate_invoice(request, order_id):
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = f'attachment; filename="invoice_{order_id}.pdf"'

    doc = SimpleDocTemplate(response)
    styles = getSampleStyleSheet()

    elements = []

    # Title
    elements.append(Paragraph("INVOICE", styles['Title']))
    elements.append(Spacer(1, 10))

    # Fetch orders with same order_id
    orders = Order.objects.filter(order_id=order_id)

    if not orders:
        elements.append(Paragraph("No order found", styles['Normal']))
        doc.build(elements)
        return response

    order = orders.first()

    # Customer Info
    elements.append(Paragraph(f"Order ID: {order_id}", styles['Normal']))
    elements.append(Paragraph(f"Name: {order.name}", styles['Normal']))
    elements.append(Paragraph(f"Address: {order.address}", styles['Normal']))
    elements.append(Paragraph(f"Phone: {order.phone}", styles['Normal']))
    elements.append(Spacer(1, 10))

    # Items
    total = 0
    elements.append(Paragraph("Items:", styles['Heading3']))

    for item in orders:
        price = item.book.price * item.quantity
        total += price

        elements.append(Paragraph(
            f"{item.book.title} - Qty: {item.quantity} - ₹{price}",
            styles['Normal']
        ))

    elements.append(Spacer(1, 10))
    elements.append(Paragraph(f"Total Amount: ₹{total}", styles['Heading2']))

    doc.build(elements)

    return response