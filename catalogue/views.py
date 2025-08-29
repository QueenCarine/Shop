from django.shortcuts import render,redirect
from .models import Product
from .forms import ProductForm

# Create your views here.


def list_products(request):
    products = Product.objects.all()
    cart_message = request.session.pop('cart_message', None)
    return render(request, "catalogue/product_list.html", {"products": products, "cart_message": cart_message})

# --- Cart logic ---
def add_to_cart(request, id):
    product = Product.objects.get(id=id)
    cart = request.session.get('cart', {})
    cart[str(product.id)] = cart.get(str(product.id), 0) + 1
    request.session['cart'] = cart
    request.session['cart_message'] = f"'{product.name}' has been added to cart successfully!"
    return redirect('view_cart')
def remove_from_cart(request, id):
    cart = request.session.get('cart', {})
    if str(id) in cart:
        del cart[str(id)]
        request.session['cart'] = cart
        request.session['cart_message'] = "Item removed from cart."
    return redirect('view_cart')

def view_cart(request):
    cart = request.session.get('cart', {})
    products = Product.objects.filter(id__in=cart.keys())
    cart_items = []
    for product in products:
        cart_items.append({
            'product': product,
            'quantity': cart[str(product.id)]
        })
    return render(request, "catalogue/cart.html", {"cart_items": cart_items})

def product_detail(request,id):
    product=Product.objects.get(id=id)
    return render(request,"catalogue/product_detail.html",{"product":product})

def create_product(request):
    if request.method == "POST":
        form = ProductForm(request.POST, request.FILES)
        if form.is_valid():
            form.save()
            return redirect("product_list")
    else:
        form = ProductForm()
    return render(request, "catalogue/product_form.html", {"form": form})

   