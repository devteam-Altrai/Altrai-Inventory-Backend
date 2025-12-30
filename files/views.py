# Create your views here.
import json
from django.http import JsonResponse
from .models import MasterStocklist
from django.shortcuts import render
from django.views.decorators.csrf import csrf_exempt
from django.views.decorators.http import require_GET


@csrf_exempt
def add_stock_item(request):
    if request.method != "POST":
        return JsonResponse({"error": "Please use POST method"}, status=400)

    try:
        data = json.loads(request.body)

        if isinstance(data, dict):
            data = [data]
        elif not isinstance(data, list):
            return JsonResponse({"error": "Invalid data format"}, status=400)

        data_fields = [
            "part_no",
            "part_type",
            "description",
            "quantity",
            "use_category",
            "part_status",
            "location",
            "remark",
        ]

        results = []

        for item in data:
            try:
                lookup = {
                    "sku_id": item.get("sku_id"),
                    "product_id": item.get("product_id"),
                }

                defaults = {
                    field: item.get(field) for field in data_fields if field in item
                }

                obj, created = MasterStocklist.objects.update_or_create(
                    **lookup, defaults=defaults
                )

                results.append(
                    {
                        "sku_id": obj.sku_id,
                        "product_id": obj.product_id,
                        "status": "created" if created else "updated",
                    }
                )

            except Exception as e:
                results.append({"status": "error", "message": str(e)})

        return JsonResponse({"results": results}, status=201)

    except json.JSONDecodeError:
        return JsonResponse({"error": "Invalid JSON data"}, status=400)


@require_GET
def get_stock_item(request):

    if request.method != "GET":
        return JsonResponse(
            {"status": "error", "message": "Please use Get Method"}, status=400
        )

    data = list(
        MasterStocklist.objects.values(
            "sku_id",
            "product_id",
            "part_no",
            "part_type",
            "description",
            "quantity",
            "use_category",
            "part_status",
            "location",
            "remark",
        )
    )

    return JsonResponse({"status": "ok", "data": data}, status=200)
