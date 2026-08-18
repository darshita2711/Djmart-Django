from django.shortcuts import render,redirect,get_object_or_404
from .models import Product,Cart,CartItem
from store.models import Variation
from django.http import HttpResponse


# Create your views here.

def _cart_id(request):
    """create the session id using this function
    we need every time session id for percular user"""

    cart_id = request.session.session_key
 
    if not cart_id:
        cart_id = request.session.create()

    return cart_id
    
def add_cart(request,product_id):
    """ add_cart() adds the cart items
    User click button add to cart then only get product and increase the quantity if
    already exits otherwise add in cart and qunatiy is 1
    
    
    User selects text ("Red", "XL") → Django finds the corresponding Variation objects 
    → Stores those objects in product_variation
    """

    product = Product.objects.get(id=product_id)
    product_variation = []
    if request.method == "POST":
        # color = request.POST['color']
        # size = request.POST['size']
        # print(color,size)

        for item in request.POST:
                key = item
                value = request.POST[key]
                
                try:
                    variation = Variation.objects.get(product=product, variation_category__iexact=key, variation_value__iexact=value)
                    print(variation,"ooooo")
                    """"Return variaon objects --Retrieve the Variation object from the database that matches the user's selected option."
                    """
                    product_variation.append(variation)
                except:
                    pass
    

    try:
        """this is session_id like generate in cart_id function like 'abc123'"""
        
        cart = Cart.objects.get(cart_id=_cart_id(request))


    except Cart.DoesNotExist:
        cart = Cart.objects.create(cart_id=_cart_id(request))
        cart.save()
    
    is_cart_item_exists = CartItem.objects.filter(product=product, cart=cart).exists() #it gives true or false answer
    # print(is_cart_item_exists,"kikikikkk.................")
    if is_cart_item_exists:
        cart_item = CartItem.objects.filter(product=product, cart=cart) 
        # cart_item have already same product like blue shirt and small size then its in this 
         # existing_variations -> database
            # current variation -> product_variation
            # item_id -> database
        ex_var_list = []
        id = []
        for item in cart_item:
            existing_variation = item.variations.all()
            print(existing_variation,"jjjj")
            ex_var_list.append(list(existing_variation))
            id.append(item.id)

            print(ex_var_list)

        if product_variation in ex_var_list:
            # increase the cart item quantity
            index = ex_var_list.index(product_variation)
            item_id = id[index]
            item = CartItem.objects.get(product=product, id=item_id)
            item.quantity += 1
            item.save()

        else:
            item = CartItem.objects.create(product=product, quantity=1, cart=cart)
            if len(product_variation) > 0:
                item.variations.clear()
                item.variations.add(*product_variation)
            item.save()
    else:
            cart_item = CartItem.objects.create(
                product = product,
                quantity = 1,
                cart = cart,
            )
            if len(product_variation) > 0:
                cart_item.variations.clear()
                cart_item.variations.add(*product_variation)
            cart_item.save()
    return redirect('cart')


    # try:
    #     """inside of cart_item we get perticular session id(abc123) and product (shirt) and quntiy is increase if not
    #     then goes to except and create new cart_item basically in first goes to except then you add the same one product(shirt) 
    #     then goes to try and increase the qunatity and you see the 2 shirts"""

    #     cart_item = CartItem.objects.create(product=product,quantity =1,cart=cart)
        
    #     if len(product_variation)>0:
    #         cart_item.variations.clear()  #if qty is 2 then merge all varitions so we need to clear for actual color with size.
    #         for item in product_variation:
    #             cart_item.variations.add(item)  #now we can see in admin panel with selected variations like what customer choose color n size
        
    #     # cart_item.quantity +=1   #previous we get only product so problem is update everytime when i add new product not create onther objct in cart page
    #                                 # so comment this line and add qty into create() and use create() instead of get()
    #     cart_item.save()
    # except CartItem.DoesNotExist:
    #     cart_item = CartItem.objects.create(
    #         product = product,
    #         cart= cart,
    #         quantity = 1,
    #     )
    #     if len(product_variation)>0:
    #         cart_item.variations.clear()
    #         for item in product_variation:
    #             cart_item.variations.add(item)
    #     cart_item.save()
    # # return HttpResponse(cart_item.product)
    # # exit()

    # return redirect('cart')

def remove_cart(request,product_id,cart_item_id):
    """remove_cart() is for decrease item from cart like 2 shirts then decrease 1 then shows 1 shirt
    if only 1 shirt then goes to else part and delete shirt data shows nothing into cart"""

    cart = Cart.objects.get(cart_id=_cart_id(request))
    product = get_object_or_404(Product,id=product_id)

    try:
        cart_item = CartItem.objects.get(product=product,cart=cart,id=cart_item_id)

        if cart_item.quantity >1:
            cart_item.quantity -=1
            cart_item.save()
        else:
            cart_item.delete()
       
    except:
        pass
    return redirect('cart')

def remove_cart_item(request,product_id,cart_item_id):
    
    """its remove all items to the cart like 2 shirts you click remove button then 2 shirts are deleted"""

    cart = Cart.objects.get(cart_id=_cart_id(request))
    product = get_object_or_404(Product,id=product_id)
    cart_item = CartItem.objects.get(product=product,cart=cart ,id=cart_item_id)
    cart_item.delete()
    return redirect('cart')

def cart(request):
    try:
        """ cart() only display the cart data
        get means gets only single data
        filter means gets all data into list but its only my data
        all means gets all data from all users not only mine so I used the filter getting only my all data"""


        cart = Cart.objects.get(cart_id=_cart_id(request))
        cart_items = CartItem.objects.filter(cart=cart, is_active=True)

        total = 0
        quantity = 0

        for item in cart_items:
            total += item.product.price * item.quantity
            quantity += item.quantity


        #Why we are adding tax calculation in view??

        """Adding tax calculation here because we need to customise this tax like 2%,3% whatever we want to apply we can do here
        if we added into model then it's fixed we are not change like universal
        basically model and view both files we do calculations 
        👉 Price → stored in DB
        👉 Subtotal → calculated from DB data
        👉 Tax → calculated from subtotal

        ✔️ Correct flow"""

        tax = (2 * total) / 100   # 2% tax
        grand_total = total + tax



    except Cart.DoesNotExist:
        cart_items = []
        total = 0
        quantity = 0
        tax = 0
        grand_total = 0

    context = {
        'cart_items': cart_items,
        'total': total,
        'quantity': quantity,
        'tax': tax,
        'grand_total': grand_total,
    }

    return render(request,'store/cart.html',context)