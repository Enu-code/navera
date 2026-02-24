import secrets
import qrcode
from io import BytesIO
from django.core.files import File
from django.db import models

def generate_qr_token():
    return secrets.token_urlsafe(8)

class Site(models.Model):
    name = models.CharField(max_length=100)
    address = models.TextField(blank=True, null=True)
    state = models.CharField(max_length=50, blank=True, null=True)
    active = models.BooleanField(default=True)

    def __str__(self):
        return self.name

class Location(models.Model):
    site = models.ForeignKey(Site, on_delete=models.CASCADE, related_name='locations')
    name = models.CharField(max_length=100)
    floor = models.CharField(max_length=50, blank=True, null=True)
    
    qr_token = models.CharField(max_length=50, unique=True, default=generate_qr_token)
    qr_enabled = models.BooleanField(default=True)
    
    # 🌟 NEW: The field that holds the actual image
    qr_image = models.ImageField(upload_to='qr_codes/', blank=True, null=True)

    def __str__(self):
        return f"{self.name} ({self.site.name})"

    # 🌟 MAGIC: Auto-generate the QR code when saving!
    def save(self, *args, **kwargs):
        if not self.qr_image:  # Only make one if it doesn't exist yet
            # The link the QR code will scan to
            qr_url = f"http://127.0.0.1:8000/q/{self.qr_token}/"
            
            # Draw the QR code
            qr = qrcode.QRCode(version=1, box_size=10, border=4)
            qr.add_data(qr_url)
            qr.make(fit=True)
            img = qr.make_image(fill_color="black", back_color="white")
            
            # Save the drawing into the Django database
            buffer = BytesIO()
            img.save(buffer, format="PNG")
            file_name = f"qr_{self.name.replace(' ', '_')}_{self.qr_token}.png"
            self.qr_image.save(file_name, File(buffer), save=False)
            
        super().save(*args, **kwargs)