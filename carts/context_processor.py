from .models import Cart, CartItem
from .views import _cart_id


def counter(request):
    """ Admin pages don’t need cart data
        Avoid unnecessary database queries
        Improve performance

        context processor must return in dictionary so like return {} if return false or true it's crash
    """

    """
    filter()  → list (QuerySet)   → safe, multiple results
    get()     → single object     → strict, can crash
    first()   → single object     → safe, no crash
    """

    cart_count = 0

    if 'admin' in request.path:
        return {}
    else:
        try:
            cart = Cart.objects.filter(cart_id=_cart_id(request)).first()
            cart_items = CartItem.objects.filter(cart=cart)
            

            for cart_item in cart_items:
                cart_count += cart_item.quantity
        except Cart.DoesNotExist:
            cart_count = 0
    return dict(cart_count=cart_count)