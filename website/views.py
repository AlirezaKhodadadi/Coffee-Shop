from django.shortcuts import render

# Create your views here.
def home(request):
    return render(request, 'website/index.html')

def about(request):
    return render(request, 'website/about.html')

def contact(request):
    return render(request, 'pages/contact.html')
                
def reservation(request):
    return render(request, "reservation/reservation.html")

def testimonials(request):
    return render(request, "testimonials/testimonials.html")