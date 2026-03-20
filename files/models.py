from django.db import models, transaction
from django.core.exceptions import ValidationError


class MasterStocklist(models.Model):
    sku_id = models.CharField(null=True, max_length=100)
    product_id = models.CharField(null=True, max_length=100)
    header = models.CharField(null=True, blank=True, max_length=100)
    description = models.CharField(null=True, blank=True, max_length=350)

    class Meta:
        unique_together = ("sku_id", "product_id")


class StockVersion(models.Model):
    key = models.IntegerField()
    part_no = models.CharField(max_length=100)
    part_type = models.CharField(blank=True, null=True, max_length=100)
    quantity = models.PositiveIntegerField(null=True)
    use_category = models.CharField(blank=True, null=True, max_length=50)
    part_status = models.CharField(blank=True, null=True, max_length=50)
    location = models.CharField(blank=True, null=True, max_length=50)
    remarks = models.CharField(blank=True, null=True, max_length=300)


class MasterBomList(models.Model):
    component = models.CharField(max_length=100, unique=True)
    description = models.CharField(max_length=250, null=True, blank=True)
    quantity = models.PositiveIntegerField(null=True, default=0)
    requirement = models.PositiveIntegerField(null=True, blank=True)

    def __str__(self):
        return self.component

    def deploy(self, deploy_qty, project):
        if deploy_qty <= 0:
            raise ValidationError("Deployment quantity must be greater than zero")

        if not project:
            raise ValidationError("Project is required")

        with transaction.atomic():
            item = MasterBomList.objects.select_for_update().get(pk=self.pk)

            if deploy_qty > item.quantity:
                raise ValidationError("Insufficient stock")

            item.quantity -= deploy_qty
            item.save()

            BomDeployment.objects.create(
                bom_item=item, project=project, deployed_qty=deploy_qty
            )


class BomDeployment(models.Model):
    bom_item = models.ForeignKey(
        MasterBomList, on_delete=models.CASCADE, related_name="deployments"
    )
    project = models.CharField(max_length=100)
    deployed_qty = models.PositiveIntegerField()
    deployed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.bom_item.component} → {self.project}"
