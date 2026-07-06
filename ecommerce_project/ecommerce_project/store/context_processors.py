"""
A "context processor" runs on every page request and injects extra
variables into every template automatically. We use it so the cart
icon in the navbar always shows the correct item count.
"""


def cart_count(request):
    cart = request.session.get('cart', {})
    count = sum(cart.values())
    return {'cart_count': count}
