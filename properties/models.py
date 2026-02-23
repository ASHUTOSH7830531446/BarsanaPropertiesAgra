from django.db import models

class Property(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    price = models.DecimalField(max_digits=12, decimal_places=2)
    location = models.CharField(max_length=200, default='Agra, Uttar Pradesh')
    image = models.ImageField(upload_to='property_images/', null=True, blank=True)
    show_image = models.BooleanField(default=False, help_text="Check this to show the image to customers.")
    contact_number = models.CharField(max_length=20)
    is_featured = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

    class Meta:
        verbose_name_plural = "Properties"
