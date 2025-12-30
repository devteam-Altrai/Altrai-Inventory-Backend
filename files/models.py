from django.db import models

class MasterStocklist(models.Model):
    sku_id = models.CharField(null=True, max_length=100)
    product_id = models.CharField(null=True, max_length=100)
    part_no = models.CharField(null=True, blank=True, max_length=100)
    part_type = models.CharField(null=True, blank=True, max_length=100)
    description = models.CharField(null=True, blank=True, max_length=250)
    quantity =  models.CharField(null=True, blank=True, max_length=50)
    use_category = models.CharField(null=True, blank=True, max_length=100)
    part_status = models.CharField(null=True, blank=True, max_length=100)
    location = models.CharField(null=True, blank=True, max_length=100)
    remark = models.CharField(null=True, blank=True, max_length=250)     

    class Meta:
        unique_together = ('sku_id', 'product_id')                  