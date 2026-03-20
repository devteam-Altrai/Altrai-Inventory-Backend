# Create your views here.
import json
from .utils import generateSKUId
from django.db import IntegrityError
from django.http import JsonResponse
from .models import MasterStocklist, MasterBomList, StockVersion
from django.core.exceptions import ValidationError
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET
from django.shortcuts import get_object_or_404, render


# MasterStocklist Views


@csrf_exempt
def add_stock_item(request):
    if request.method != "POST":
        return JsonResponse(
            {"status": "error", "Message": "PLease use POST"}, status=400
        )
    try:
        data = json.loads(request.body)

        product_id = data.get("product_id")
        sku_id = generateSKUId()
        obj = MasterStocklist.objects.create(product_id=product_id, sku_id=sku_id)
        obj.save()

        return JsonResponse(
            {"status": "success", "Message": "Request successfull"}, status=200
        )
    except Exception as e:
        return JsonResponse({"status": "Error", "Message": e}, status=500)


@require_GET
def get_stock_item(request):

    if request.method != "GET":
        return JsonResponse(
            {"status": "error", "message": "Please use Get Method"}, status=400
        )

    data = list(
        MasterStocklist.objects.all()
        .order_by("sku_id")
        .values(
            "id",
            "sku_id",
            "product_id",
            "header",
            "description",
        )
    )

    return JsonResponse({"status": "ok", "data": data}, status=200)


@csrf_exempt
def update_stock_item(request, item_id):
    if request.method != "PATCH":
        return JsonResponse(
            {"status": "error", "message": "Please use PATCH method"}, status=405
        )

    try:
        item = MasterStocklist.objects.get(id=item_id)
    except MasterStocklist.DoesNotExist:
        return JsonResponse(
            {"status": "error", "message": "Item not found"}, status=404
        )

    try:
        data = json.loads(request.body)
    except json.JSONDecodeError:
        return JsonResponse({"status": "error", "message": "Invalid JSON"}, status=400)

    allowed_fields = [
        "product_id",
        "header",
        "description",
    ]

    updated_fields = []

    for field in allowed_fields:
        if field in data:
            setattr(item, field, data[field])
            updated_fields.append(field)

    if not updated_fields:
        return JsonResponse(
            {"status": "error", "message": "No valid fields provided"}, status=400
        )

    item.save(update_fields=updated_fields)

    return JsonResponse(
        {
            "status": "success",
            "message": "Stock item updated successfully",
            "updated_fields": updated_fields,
        },
        status=200,
    )


@csrf_exempt
def add_version(request):
    if request.method != "POST":
        return JsonResponse(
            {"status": "Error", "Message": "Please use POST method"}, status=400
        )
    try:
        data = json.loads(request.body)

        key = data.get("key")
        part_no = data.get("part_no")

        obj = StockVersion.objects.create(key=key, part_no=part_no)
        obj.save()

        return JsonResponse({"Status": "error", "Message": "Version added"}, status=200)
    except Exception as e:
        return JsonResponse({"status": "Error", "Message": e}, status=500)


@csrf_exempt
def update_version(request, item_id):
    if request.method != "PATCH":
        return JsonResponse(
            {"status": "Error", "Message": "Please use a PATCH method"}, status=400
        )
    try:
        item = get_object_or_404(StockVersion, key=item_id)
    except StockVersion.DoesNotExist:
        return JsonResponse(
            {"Status": "error", "message": "Item not found"}, status=404
        )
    try:
        data = json.loads(request.body)

        allowed_fields = [
            "part_type",
            "quantity",
            "use_category",
            "part_status",
            "loaction",
            "remarks",
        ]
        updated = []
        for field in allowed_fields:
            if field in data:
                setattr(item, field, data[field])
                updated.append(field)
        if not updated:
            return JsonResponse(
                {"status": "error", "message": "No valid field was provide"}, status=400
            )
        item.save(update_fields=updated)

        return JsonResponse(
            {"status": "success", "message": "data saved sucessfully"}, status=200
        )
    except Exception as e:
        return JsonResponse({"Status": "error", "Message": e}, status=500)


@csrf_exempt
def get_version(request, item_id):
    if request.method != "GET":
        return JsonResponse(
            {"status": "error", "message": "Please use GET method"}, status=400
        )

    data = list(StockVersion.objects.filter(key=item_id).values())

    if not data:
        return JsonResponse(
            {"status": "error", "message": "Item does not exist"}, status=404
        )

    return JsonResponse({"status": "success", "data": data}, status=200)


# End of MasterStocklist Views


# MasterBomList Views
@csrf_exempt
def add_bom_item(request):
    if request.method != "POST":
        return JsonResponse(
            {"Status": "error", "message": "Please use POST Method"}, status=400
        )

    try:
        data = json.loads(request.body)

        component = data.get("component")
        quantity = data.get("quantity", 0)

        if not component:
            return JsonResponse(
                {"Status": "error", "message": "component is required"}, status=400
            )

        obj = MasterBomList.objects.create(component=component, quantity=quantity)

        return JsonResponse(
            {
                "Status": "success",
                "message": "BOM item created successfully",
                "id": obj.id,
            },
            status=201,
        )

    except IntegrityError:
        return JsonResponse(
            {"Status": "error", "message": "Component already exists"}, status=400
        )

    except Exception as e:
        return JsonResponse({"Status": "error", "message": str(e)}, status=500)


@csrf_exempt
def update_bom_item(request, item_id):
    if request.method != "POST":
        return JsonResponse({"error": "POST only"}, status=405)

    try:
        data = json.loads(request.body)

        bom_item = get_object_or_404(MasterBomList, pk=item_id)

        if "quantity" in data:
            bom_item.quantity = int(data["quantity"])

        if "description" in data:
            bom_item.description = data["description"]

        if "requirement" in data:
            bom_item.requirement = int(data["requirement"])

        bom_item.save()

        return JsonResponse({"status": "ok", "message": "successfull"})

    except Exception as e:
        return JsonResponse({"error": str(e)}, status=500)


@csrf_exempt
def update_project_detail(request):
    try:
        data = json.loads(request.body)

        bom_item = MasterBomList.objects.get(id=data["bom_item_id"])
        bom_item.deploy(deploy_qty=int(data["quantity"]), project=data["project"])

        return JsonResponse({"status": "success", "message": "Deployed successfully"})

    except MasterBomList.DoesNotExist:
        return JsonResponse({"error": "BOM item not found"}, status=404)

    except Exception as e:
        return JsonResponse({"error": str(e)}, status=400)


@require_GET
def get_bom_item(request):
    bom_items = MasterBomList.objects.prefetch_related("deployments")

    data = []
    for item in bom_items:
        data.append(
            {
                "id": item.id,
                "component": item.component,
                "description": item.description,
                "available_quantity": item.quantity,
                "requirement": item.requirement,
                "deployments": [
                    {
                        "project": d.project,
                        "quantity": d.deployed_qty,
                        "deployed_at": d.deployed_at,
                    }
                    for d in item.deployments.all()
                ],
            }
        )

    return JsonResponse({"status": "success", "data": data}, status=200)


# MasterBomlist views ends here
