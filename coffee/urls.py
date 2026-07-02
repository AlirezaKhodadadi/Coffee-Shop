from django.urls import path
from . import views

urlpatterns = [
    path("", views.coffee_home, name="coffee_home"),
    path("", views.about_cafe_page, name="about"),
    path("", views.cafe_service_page, name="service"),
    path("", views.testimonials, name="testimonials"),
]
