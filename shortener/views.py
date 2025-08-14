from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.urls import reverse
from .models import URL
import json

def home(request):
    return render(request, 'home.html')

@csrf_exempt
def shorten_url(request):
    if request.method == 'POST':
        data = json.loads(request.body)
        original_url = data.get('url')
        
        if not original_url:
            return JsonResponse({'error': 'URL is required'}, status=400)
        
        if not original_url.startswith(('http://', 'https://')):
            original_url = 'https://' + original_url
        
        url_obj, created = URL.objects.get_or_create(original_url=original_url)
        short_url = request.build_absolute_uri(reverse('redirect_url', args=[url_obj.short_code]))
        qr_code = url_obj.generate_qr_code(short_url)
        
        return JsonResponse({
            'short_url': short_url,
            'short_code': url_obj.short_code,
            'original_url': original_url,
            'qr_code': qr_code
        })

def redirect_url(request, short_code):
    url_obj = get_object_or_404(URL, short_code=short_code)
    return redirect(url_obj.original_url)