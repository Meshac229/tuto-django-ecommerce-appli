from django.db import models

# Create your models here.
class Product(models.Model):
    title = models.CharField(max_length=255)
    description= models.TextField()
    price = models.DecimalField(max_digits=6, decimal_places=2)
    inventory = models.IntegerField(default=1)
    category = models.ForeignKey('Category', on_delete=models.PROTECT)
    promotion = models.ManyToManyField('Promotion', related_name='products')
    transport_cost = models.DecimalField(max_digits=8, decimal_places=2, default=0.00)

class Promotion(models.Model):
    description = models.CharField(max_length = 255)
    discount = models.FloatField()

class Order(models.Model):
    PENDING  = 'P'
    COMPLETED = 'C'
    FAILD = 'F'

    PAYMENT_STATUS = [
        {PENDING, "Pending"},
        {COMPLETED, "Completed"},
        {FAILD, "Faild"},
    ]

    placed_at = models.DateTimeField(auto_now_add=True)
    status_payment = models.CharField(max_length=15, choices = PAYMENT_STATUS, default=PENDING)
    custumer = models.ForeignKey('Custumer', on_delete=models.PROTECT)


class OrderItems(models.Model):
    order = models.ForeignKey('Order', on_delete=models.PROTECT)
    product = models.ForeignKey('Product', on_delete=models.PROTECT)
    quantity = models.PositiveSmallIntegerField()
    unit_price = models.DecimalField(max_digits=8, decimal_places=2)


class Custumer(models.Model):
    first_name = models.CharField(max_length=250)
    last_name = models.CharField(max_length=250)
    email = models.EmailField(unique=True)
    phone = models.CharField(max_length=250)

class Address(models.Model):
    city = models.CharField(max_length=250)
    street = models.CharField(max_length=250)
    custumer = models.OneToOneField(Custumer,on_delete=models.CASCADE,primary_key=True)

class Cart(models.Model):
    created_at = models.DateTimeField(auto_now_add=True)

class CartItems(models.Model):
    cart = models.ForeignKey('Cart', on_delete=models.CASCADE)
    product = models.ForeignKey('Product', on_delete=models.CASCADE)
    quantity = models.PositiveSmallIntegerField()

class Category(models.Model):
    name = models.CharField(max_length=250)
