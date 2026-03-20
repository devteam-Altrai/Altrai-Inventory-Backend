from . import views
from django.urls import path, include

urlpatterns = [
    path(
        "add_stock_item/", views.add_stock_item, name="add_stock_item"
    ),  # This endpoint is used to store data into the MasterStocklist model
    path(
        "get_stock_item/", views.get_stock_item, name="get_stock_item"
    ),  # This endpoint is used to retrieve data from the MasterStocklist model
    path(
        "update_stock/<int:item_id>/",
        views.update_stock_item,
        name="update_stock_item",
    ),  # This endpoint is used to update the exsisting stock in the master stock model.
    path(
        "add_version/", views.add_version, name="add_version"
    ),  # This endpoint is used to add version to existing project of the master stocktable
    path(
        "update_version/<int:item_id>/", views.update_version, name="update_version"
    ),  # This endpoint will edit the version details
    path(
        "get_version/<int:item_id>/", views.get_version, name="get_version"
    ),  # This endpoint gets the version details of a version
    path(
        "add_bom_item/", views.add_bom_item, name="add_bom_item"
    ),  # This endpoint will be add new entry to the MasterBomlist model
    path(
        "get_bom_item/", views.get_bom_item, name="get_bom_item"
    ),  # This endpoint is used to rertrieve the data from the MasterBomlsit model
    path(
        "update_bom/<int:item_id>/item/", views.update_bom_item, name="update_bom_item"
    ),  # This endpoint is used to update the data in MasterBomlist model
    path(
        "update_project/", views.update_project_detail, name="update_project_detail"
    ),  # This endpoint is used to update the data in MasterBomlist model
]
