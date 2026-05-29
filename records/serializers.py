from rest_framework import serializers
from .models import StudentRecord

class StudentRecordSerializer(serializers.ModelSerializer):
    decrypted_payment_card = serializers.SerializerMethodField()

    class Meta:
        model = StudentRecord
        fields = ['id', 'owner', 'full_name', 'course', 'year_level', 'encrypted_payment_card', 'decrypted_payment_card']
        extra_kwargs = {'encrypted_payment_card': {'write_only': True}} # Hide raw encrypted field on write

    def get_decrypted_payment_card(self, obj):
        return obj.decrypted_card