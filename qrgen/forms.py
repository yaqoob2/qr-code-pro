from django import forms
from .models import QRLog

class QRForm(forms.ModelForm):
    class Meta:
        model = QRLog
        fields = ['data', 'qr_color', 'bg_color', 'box_size', 'border', 'error_correction', 'logo']
        widgets = {
            'data': forms.TextInput(attrs={
                'class': 'form-input',
                'placeholder': 'Enter content to encode...',
                'id': 'qr_data'
            }),
            'qr_color': forms.TextInput(attrs={
                'type': 'color',
                'class': 'color-picker'
            }),
            'bg_color': forms.TextInput(attrs={
                'type': 'color',
                'class': 'color-picker',
                'value': '#FFFFFF'
            }),
            'box_size': forms.NumberInput(attrs={
                'class': 'form-input',
                'min': '4',
                'max': '20'
            }),
            'border': forms.NumberInput(attrs={
                'class': 'form-input',
                'min': '1',
                'max': '10'
            }),
            'error_correction': forms.Select(attrs={
                'class': 'form-input'
            }),
            'logo': forms.FileInput(attrs={
                'class': 'file-input',
                'accept': 'image/*'
            }),
        }
        labels = {
            'data': 'Content',
            'qr_color': 'QR Code Color',
            'bg_color': 'Background Color',
            'box_size': 'Box Size',
            'border': 'Border Size',
            'error_correction': 'Error Correction Level',
            'logo': 'Center Logo (Optional)'
        }
