from django.db import models


class Category(models.Model):
    category_name = models.CharField(max_length=100)
    category_image = models.ImageField(upload_to='categories')

    def __str__(self):
        return self.category_name


class Product(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    product_name = models.CharField(max_length=200)
    price = models.PositiveIntegerField()
    article_number = models.PositiveIntegerField(unique=True)
    is_official = models.BooleanField(default=False)
    video = models.FileField(upload_to='videos/', null=True, blank=True)
    description = models.TextField()
    created_date = models.DateTimeField(auto_now_add=True)
    owner = models.IntegerField()

    def __str__(self):
        return self.product_name


class ProductImage(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='images')
    product_image = models.ImageField(upload_to='products')

    def __str__(self):
        return self.product.product_name