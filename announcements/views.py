from django.shortcuts import render

def home(request):
    return render(request, "home.html")

def announcement_list(request):
    announcements = [
        {'id': 1, 'title': 'Arknights: The Masses Travel Update', 'content': 'SAVE THE DATE! OCTOBER 14'},
        {'id': 2, 'title': 'Asynchronus Classes!', 'content': 'No classes for the entire week due to outbreak!'},
    ]
    return render(request, 'announcements/list.html', {'announcements': announcements})

def announcement_detail(request, id):
    announcements = [
        {'id': 1, 'title': 'Arknights: The Masses Travel Update', 'content': 'SAVE THE DATE! OCTOBER 14'},
        {'id': 2, 'title': 'Asynchronus Classes!', 'content': 'No classes for the entire week due to outbreak!'},
    ]
    announcement = next((a for a in announcements if a['id'] == id), None)
    if announcement:
        return render(request, 'announcements/detail.html', {'announcement': announcement})
    else:
        return render(request, 'announcements/not_found.html', status=404)