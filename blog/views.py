from django.shortcuts import render

from blog.models import Home, Product, Cars


# Create your views here.
def index(request):
    home = Home.objects.all()
    product = Product.objects.all()
    car = Cars.objects.all()
    context = {
        'home': home,
        'product': product,
        'car': car,
    }

    return render(request, 'index.html', context=context)

def contact(request):
    return render(request, 'contact.html')