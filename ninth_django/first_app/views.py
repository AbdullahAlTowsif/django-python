from django.shortcuts import render
from datetime import datetime, timedelta
from django.http import HttpResponse
# Create your views here.

# cookie --> client db
def home(request):
    response = render(request, 'home.html')
    # response.set_cookie('name', 'rahim', max_age=60)
    response.set_cookie('name', 'rahim', expires=datetime.utcnow()+timedelta(days=7))
    return response

def get_cookie(request):
    name = request.COOKIES.get('name')
    return render(request, 'get_cookie.html', {'name':name})

def delete_cookie(request):
    response = render(request, 'del.html')
    response.delete_cookie('name')
    return response

# session --> backend db | real db

def set_session(request):
    data = {
        'name': 'rahim',
        'age': 23,
        'language': 'bangla',
    }
    print(request.session.get_session_cookie_age())
    print(request.session.get_expiry_date())
    request.session.update(data)
    return render(request, 'home.html')

def get_session(request):
    if 'name' in request.session:
        name = request.session.get('name', 'Guest')
        request.session.modified = True # it increase the session time once get request done
        return render(request, 'get_session.html', {'name': name})
    else:
        return HttpResponse("Your session has been expired")

def delete_session(request):
    # delete a particular session
    # del request.session['name']
    
    # delete the whole session
    request.session.flush()
    
    return render(request, 'del.html')