from django.shortcuts import render


# Create your views here.
def coffee_home(request):
    return render(request, "website/index.html")


def about_cafe_page(request):
    return render(request, "about/about.html")


def cafe_service_page(request):
    return render(request, "service/service.html")


def testimonials(request):
    return render(request, "testimonials/testimonials.html")
