from django.shortcuts import render, get_object_or_404
from . models import Product
from category.models import Category
from carts.models import CartItem
from carts.views import _cart_id
from django.core.paginator import EmptyPage,Page,Paginator
from django.db.models import Q
# Create your views here.

def store(request,category_slug=None):
    categories = None
    products = None,

    if category_slug !=None:
        categories = get_object_or_404(Category,slug= category_slug)
        products = Product.objects.filter(category=categories,is_available = True)
        paginator = Paginator(products,1)
        page = request.GET.get('page')
        paged_products = paginator.get_page(page)
        product_count = products.count()
    else:
        products = Product.objects.all().filter(is_available = True)
        paginator = Paginator(products,1)
        page = request.GET.get('page')
        paged_products = paginator.get_page(page)


        #we calculate the total product for display to the html
        product_count = products.count()

    context ={
        'products':paged_products,
        'products_count':product_count,
    }
    return render(request,'store/store.html', context)


def product_detail(request,category_slug,product_slug):
    try:
        """its gets all data from product table match with category and product slug
        category__slug means get data from catgory table and this is forign key so we write like that
        example match shoes and product slug is nike-shoes get this data only and shows all details from this product
        if product not avalible then gives error / exactions """

        """In_cart filter means we check this item is exists or not in the cart if exist then add to cart button disable otherwise enable
        so we check with cart_id and product
        like    SELECT * FROM cartitem
                WHERE cart.cart_id = 'ABC123'
                AND product_id = 1"""

        print(category_slug,product_slug,"llllll")
        single_product = Product.objects.get(category__slug=category_slug, slug=product_slug)

    
        in_cart = CartItem.objects.filter(cart__cart_id=_cart_id(request),product=single_product).exists()
        
    except Exception as e:
        raise e
    
    context = {
        'single_product': single_product,
        'in_cart':in_cart
    }
    return render (request, 'store/product_detail.html',context)

def search(request):
    """Get data from name keyword we use .GET"""
    
    if 'keyword' in request.GET:
        keyword = request.GET['keyword']
        if keyword:
            products = Product.objects.order_by('-created_date').filter(Q(description__icontains=keyword) | Q(product_name__icontains=keyword))
            products_count = products.count()
    context = {
        'products': products,
        'products_count': products_count,
    }
    return render(request, 'store/store.html', context)
    