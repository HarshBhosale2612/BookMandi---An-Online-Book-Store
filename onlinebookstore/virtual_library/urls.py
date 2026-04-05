from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('cart/', views.cart, name='cart'),
    path('add/<int:book_id>/', views.add_to_cart, name='add_to_cart'),
    path('remove/<int:id>/', views.remove_from_cart, name='remove'),
    path('order/', views.place_order, name='order'),
    path('login/', views.login_view, name='login'),
    path('signup/', views.signup_view, name='signup'),
    path('books/', views.all_books, name='books'),
    path('logout/', views.logout_view, name='logout'),
    path('order-success/<uuid:order_id>/', views.order_success, name='order_success'),
    path('increase/<int:id>/', views.increase_qty, name='increase'),
    path('decrease/<int:id>/', views.decrease_qty, name='decrease'),
    path('clear/', views.clear_cart, name='clear_cart'),
    path('payment/', views.payment, name='payment'),
    path('orders/', views.order_history, name='orders'),
    path('orders/<uuid:order_id>/', views.order_detail, name='order_detail'),
    path('payment/', views.payment, name='payment'),
    path('order/', views.place_order, name='place_order'),
    path("order_history/",views.order_history,name='order_history'),
    path('book/<int:book_id>/', views.book_detail, name='book_detail'),
    path('review/<int:book_id>/', views.add_review, name='add_review'),
    path('invoice/<uuid:order_id>/', views.generate_invoice, name='invoice'),
]