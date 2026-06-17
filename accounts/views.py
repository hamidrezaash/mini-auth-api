from django.shortcuts import render
from django.http import JsonResponse
from django.contrib.auth.models import User 
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import authenticate
from django.conf import settings
from datetime import datetime, timedelta
import jwt



@csrf_exempt
def register(request):
    if request.method == "POST":    
        username = request.POST.get("username")
        password = request.POST.get("password")
        
        if not username or not password:
            return JsonResponse({
                "error": "username and password are required"
            })
        if len(password) < 6 :
            return JsonResponse({"message" : "password must be at least 6 characters"})
        
        if User.objects.filter(username=username).exists():
            return JsonResponse ({"error" : "this username is already exist"})

        User.objects.create_user(
            username=username,
            password=password
        )

        return JsonResponse({
            "message": "user created successfully"
        })


from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from django.contrib.auth import authenticate
from django.conf import settings
from datetime import datetime, timedelta
import jwt


@csrf_exempt
def login(request):
    if request.method == "POST":

        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(
            username=username,
            password=password
        )

        if user is None:
            return JsonResponse({
                "error": "invalid credentials"
            }, status=401)

        payload = {
            "id": user.id,
            "exp": datetime.utcnow() + timedelta(hours=1)
        }

        token = jwt.encode(
            payload,
            settings.SECRET_KEY,
            algorithm="HS256"
        )

        return JsonResponse({
            "token": token
        })

    return JsonResponse({
        "error": "Only POST method allowed"
    }, status=405)


@csrf_exempt
def profile(request):

    auth = request.headers.get("Authorization")

    if not auth:
        return JsonResponse({
            "error": "token required"
        }, status=401)

    token = auth.split(" ")[1]

    try:

        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=["HS256"]
        )

        user = User.objects.get(id=payload["id"])

        return JsonResponse({
            "username": user.username
        })

    except jwt.ExpiredSignatureError:
        return JsonResponse({
            "error": "token expired"
        }, status=401)

    except jwt.InvalidTokenError:
        return JsonResponse({
            "error": "invalid token"
        }, status=401)

    except User.DoesNotExist:
        return JsonResponse({
            "error": "user not found"
        }, status=404)