from .models import MasterStocklist


def generateSKUId():
    key = "SKEU-AT"
    prefix_str = "SKEU-AT"

    last_entry = (
        MasterStocklist.objects.filter(sku_id__contains=key).order_by("-id").first()
    )

    if not last_entry:
        new_number = 1
    else:
        last_id = last_entry.sku_id.split("T")[-1]
        new_number = int(last_id) + 1
    return f"{prefix_str}{str(new_number).zfill(3)}"
