from . import views
from django.urls import path, include

urlpatterns = [
    path(
        "add_stock_item/", views.add_stock_item, name="add_stock_item"
    ),  # This endpoint is used to store data into the MasterStocklist model
    path(
        "get_stock_item/", views.get_stock_item, name="get_stock_item"
    ),  # This endpoint is used to retrieve data from the MasterStocklist model
]
