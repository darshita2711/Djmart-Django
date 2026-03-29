from django.shortcuts import render, get_object_or_404
from . models import Product
from category.models import Category

# Create your views here.

def store(request,category_slug=None):
    categories = None
    products = None,

    if category_slug !=None:
        categories = get_object_or_404(Category,slug= category_slug)
        products = Product.objects.filter(category=categories,is_available = True)
        product_count = products.count()
    else:
        products = Product.objects.all().filter(is_available = True)

        #we calculate the total product for display to the html
        product_count = products.count()

    context ={
        'products':products,
        'products_count':product_count,
    }
    return render(request,'store/store.html', context)


def product_detail(request,category_slug,product_slug):
    try:
        """its gets all data from product table match with category and product slug
        category__slug means get data from catgory table and this is forign key so we write like that
        example match shoes and product slug is nike-shoes get this data only and shows all details from this product
        if product not avalible then gives error / exactions """
        single_product = Product.objects.get(category__slug=category_slug, slug=product_slug)
        
    except Exception as e:
        raise e
    
    context = {
        'single_product': single_product
    }
    return render (request, 'store/product_detail.html',context)