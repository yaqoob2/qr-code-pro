from django.shortcuts import render, redirect, get_object_or_404
import os
from django.core.files.base import ContentFile
from .forms import QRForm
from .services import QRService
from .models import QRLog

def index(request):
    if request.method == 'POST':
        form = QRForm(request.POST, request.FILES)
        if form.is_valid():
            qr_log = form.save(commit=False)
            
            # Generate the image
            _, img_bytes = QRService.generate_qr(
                data=qr_log.data,
                qr_color=qr_log.qr_color,
                bg_color=qr_log.bg_color,
                box_size=qr_log.box_size,
                border=qr_log.border,
                error_correction=qr_log.error_correction,
                logo=qr_log.logo
            )
            
            # Save the file
            filename = f"qr_{os.urandom(4).hex()}.png"
            qr_log.image.save(filename, ContentFile(img_bytes), save=True)
            
            return redirect('qrgen:result', pk=qr_log.pk)
    else:
        form = QRForm()
    
    return render(request, 'qrgen/index.html', {'form': form})

def result(request, pk):
    qr_log = get_object_or_404(QRLog, pk=pk)
    return render(request, 'qrgen/result.html', {'qr_log': qr_log})
