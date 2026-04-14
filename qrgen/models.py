from django.db import models

class QRLog(models.Model):
    ERROR_CORRECTION_CHOICES = [
        ('L', 'Low (7%)'),
        ('M', 'Medium (15%)'),
        ('Q', 'Quartile (25%)'),
        ('H', 'High (30%)'),
    ]

    data = models.TextField()
    image = models.ImageField(upload_to='generated/')
    qr_color = models.CharField(max_length=7, default='#000000')
    bg_color = models.CharField(max_length=7, default='#FFFFFF')
    box_size = models.IntegerField(default=10)
    border = models.IntegerField(default=4)
    error_correction = models.CharField(max_length=1, choices=ERROR_CORRECTION_CHOICES, default='M')
    logo = models.ImageField(upload_to='logos/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"QR for {self.data[:20]} at {self.created_at}"
