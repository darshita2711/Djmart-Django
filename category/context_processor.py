from .models import Category

def menu_links(request):
    """
    Fetches all categories from the database
    Sends them automatically to every template because use the context processor
    Used for global UI elements like navbar dropdown
    """
    links = Category.objects.all()
    return dict(links=links)