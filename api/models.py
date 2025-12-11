import uuid
from django.db import models
from django.contrib.auth.models import AbstractUser


class User(AbstractUser):
    """
    Custom User model extending Django's AbstractUser.
    Additional fields can be added here as needed.
    """

    pass


""""here we store all the products """


class Product(models.Model):
    """
    Model representing a product in the inventory.
    """

    name = models.CharField(max_length=255)
    description = models.TextField(blank=True, null=True)
    price = models.DecimalField(max_digits=10, decimal_places=2 )
    stock = models.PositiveIntegerField()
    image = models.ImageField(upload_to="products/", blank=True, null=True)

    def __str__(self):
        return self.name

    @property
    def stock_status(self):
        return "In Stock" if self.stock > 0 else "Out of Stock"


""" which user order and what product orders many to many and order status an order can have multiple items"""


class Order(models.Model):
    class statusChoices(models.TextChoices):
        PENDING = "PENDING", "Pending"
        SHIPPED = "SHIPPED", "Shipped"
        DELIVERED = "DELIVERED", "Delivered"
        CANCELED = "CANCELED", "Canceled"

    """
    Model representing an order placed by a user.  """

    order_id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="orders")
    created_at = models.DateTimeField(auto_now_add=True)
    status = models.CharField(
        max_length=10, choices=statusChoices.choices, default=statusChoices.PENDING
    )
    products = models.ManyToManyField(Product, through="OrderItem")

    def __str__(self):
        return f"Order {self.order_id} by {self.user.username}"


class OrderItem(models.Model):
    """
    Intermediate model representing an item in an order.
    """

    order = models.ForeignKey(Order, on_delete=models.CASCADE, related_name="items")
    product = models.ForeignKey(Product, on_delete=models.CASCADE)
    quantity = models.PositiveIntegerField()

    def __str__(self):
        return f"{self.quantity} of {self.product.name} in Order {self.order.order_id}"

    @property
    def total_price(self):
        return self.quantity * self.product.price
