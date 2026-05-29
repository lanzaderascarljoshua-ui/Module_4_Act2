from django.db import models
from django.contrib.auth.models import User
from .encryption import encrypt_data, decrypt_data

class StudentRecord(models.Model):
    owner = models.ForeignKey(User, on_delete=models.CASCADE)
    full_name = models.CharField(max_length=100)
    course = models.CharField(max_length=50)
    year_level = models.IntegerField()
    
    encrypted_payment_card = models.CharField(max_length=255, blank=True, null=True)

    def save(self, *args, **kwargs):
        if self.encrypted_payment_card and not self.encrypted_payment_card.startswith('gAAAAA'):
            self.encrypted_payment_card = encrypt_data(self.encrypted_payment_card)
        super().save(*args, **kwargs)

    @property
    def decrypted_card(self):
        return decrypt_data(self.encrypted_payment_card)

    def __str__(self):
        return self.full_name