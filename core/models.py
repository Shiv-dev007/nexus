from django.db import models
from django.conf import settings

# Create your models here.
class Product(models.Model):
    name = models.CharField(max_length=100)
    sku = models.CharField(max_length=50,unique=True)
    selling_price = models.DecimalField(max_digits=10,decimal_places=2)
    quantity = models.PositiveBigIntegerField(default=0)
    description = models.TextField(null=True,blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

class Supplier(models.Model):
    supplier_name = models.CharField(max_length=100)
    email = models.EmailField(blank=True,null=True)
    phone = models.CharField(max_length=20,blank = True,null=True)
    address = models.TextField(blank = True,null=True)
    created_at = models.DateTimeField(auto_now_add=True)

class Purchase(models.Model):
    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        related_name="purchases"
    )

    supplier = models.ForeignKey(
        Supplier,
        on_delete=models.PROTECT,
        related_name="purchases"
    )

    quantity = models.PositiveIntegerField()
    purchase_price = models.DecimalField(
        max_digits=10,
        decimal_places=2
    )

    purchase_date = models.DateTimeField(auto_now_add=True)

    invoice_number = models.CharField(
        max_length=100,
        blank=True,
        null=True
    )

class StockMovement(models.Model):
    class MovementType(models.TextChoices):
            In = "In","Stock In"
            Out = "Out","Stock Out"

    Product = models.ForeignKey(Product,on_delete=models.PROTECT,related_name="stock_movements")
    movement_type = models.CharField(max_length=3,choices=MovementType.choices)
    quantity = models.PositiveIntegerField()
    refrence = models.CharField(max_length=100,blank = True,null = True)
    created_at = models.DateTimeField(auto_now_add=True)


class StockAdjustment(models.Model):

    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending"
        APPROVED = "APPROVED", "Approved"
        REJECTED = "REJECTED", "Rejected"

    product = models.ForeignKey(
        Product,
        on_delete=models.PROTECT,
        related_name="adjustments"
    )

    requested_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="stock_adjustments"
    )

    current_quantity = models.PositiveIntegerField()
    proposed_quantity = models.PositiveIntegerField()

    reason = models.TextField()

    status = models.CharField(
        max_length=10,
        choices=Status.choices,
        default=Status.PENDING
    )

    created_at = models.DateTimeField(auto_now_add=True)
class Approval(models.Model):

    class Decision(models.TextChoices):
        PENDING = "PENDING", "Pending"
        APPROVED = "APPROVED", "Approved"
        REJECTED = "REJECTED", "Rejected"

    adjustment = models.ForeignKey(
        StockAdjustment,
        on_delete=models.PROTECT,
        related_name="approvals"
    )

    approver = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="approval_decisions"
    )

    approval_level = models.PositiveSmallIntegerField()

    decision = models.CharField(
        max_length=10,
        choices=Decision.choices,
        default=Decision.PENDING
    )

    comments = models.TextField(blank=True, null=True)
    decided_at = models.DateTimeField(blank=True, null=True)