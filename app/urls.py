from django.urls import path
from .views import home, delete_product, edit_product, add_product

urlpatterns = [
    path("", home, name="home"),
    path("add/", add_product, name="add"),
    path("delete/<int:id>", delete_product, name="delete"),
    path("edit/<int:id>", edit_product, name="edit"),
]

