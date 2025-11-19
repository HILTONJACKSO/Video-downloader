from django.shortcuts import render
from django.http import FileResponse
import yt_dlp
import os

def index(request):
    if request.method == 'POST':
        url = request.POST.get('url')
        if url:
            try:
                ydl_opts = {
                    'format': 'best',
                    'outtmpl': '%(title)s.%(ext)s',
                }
                with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                    info = ydl.extract_info(url, download=True)
                    filename = ydl.prepare_filename(info)
                
                response = FileResponse(open(filename, 'rb'), as_attachment=True)
                # Clean up file after serving (optional, but good for temp files)
                # For now, we keep it simple and let the user manage files or add cleanup later
                return response
            except Exception as e:
                return render(request, 'yt_downloader_app/index.html', {'error': str(e)})
    return render(request, 'yt_downloader_app/index.html')
