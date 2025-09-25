from django.shortcuts import render


def home(request):
    context = {
        'title': 'home',
        'features': [
            'Dion Mark Balida', 'BSIT-3B', 'balidadionmark@gmail.com'
        ],
    }
    return render(request, 'home.html', context)


def announcement(request):
    context = {
        'title': 'announcement',
        'featured': [
            'ma-practice', 'magtrabaho assignments', 'maglunch kanda cath'
        ],
    }
    return render(request, 'announcement.html', context)

def gallery(request):
    images = [
        'dm.jpg', 'ion.jpg', 'mark.jpg', 
    ]
    return render(request, 'gallery.html', {'images': images})
