from django.shortcuts import render
# Create your views here.
#user interface ke lie hn ya fiel

from django.http import JsonResponse  #json format ma respnse bhejta hn
from django.views.decorators.csrf import csrf_exempt  #token validation hata deta hn import for api
from django.views.decorators.http import require_http_methods  #@ admin temple hota hn passwrd le ga
from .models import Todo
import json


#helper function for the purpose of cross origin request (CORS)#(client se backend ka connection hota hn)

def cros_response(response):
    response["Access-Control-Allow-Origin"] = "*"
    response["Access-Control-Allow-Methods"] = "GET,POST,PUT,DELETE,PATCH,OPTIONS"
    response["Access-Control-Allow-Header"] =  "Content-Type"
    return response

    # excaptional heandling:
    # agar chale to isis chalo nhi chale to isie dekhao


#get all todos
@csrf_exempt
@require_http_methods(["GET","OPTIONS"])
def get_todos(request):
    if request.method == "OPTIONS":
        return cros_response(JsonResponse({}))
    todos = Todo.objects.all().order_by('-created_at')
    data = []
    for todo in todos:
        data.append({
            'id': todo.id,
            'title':todo.title,
            'completed':todo.completed,
            'created_at':todo.created_at.strftime("%Y-%m-%d %H:%M:%S")})

    return cros_response(JsonResponse({'todos':data}, safe=False))

#POST create new todo

@csrf_exempt
@require_http_methods(["POST","OPTIONS"])
def create_todo(request):
    if request.method=="OPTIONS":
        return cros_response(JsonResponse({}))
    
    try:

        data=json.loads(request.body)
        todo = Todo.objects.create(
            title = data['title'],
            completed=False
        )
        return cros_response(JsonResponse({
            'success':True,
            'id':todo.id,

        }))
    except Exception as e:
        return cros_response(JsonResponse({'error':str(e)},status=400)) 


# PUT Todos

@csrf_exempt
@require_http_methods(["PUT","OPTIONS"])
def update_todo(request, todo_id):
    if request.method == "OPTIONS":
        return cros_response(JsonResponse({}))
    
    try:
        todo=Todo.objects.get(id=todo_id)
        data = json.loads(request.body)
        if 'title' in data:
            todo.title = data['title']
        if 'completed' in data:
            todo.completed = data['completed']

        todo.save()
        return cros_response(JsonResponse({'success':True, 'message':'Updated!'}))
    except Todo.DoesNotExist:
        return cros_response(JsonResponse({'error':'Todo not Found'}, status=404))
    

#Delete Todo
@csrf_exempt
@require_http_methods(["DELETE","OPTIONS"])
def delete_todo(request, todo_id):
    if request.method == "OPTIONS":
        return cros_response(JsonResponse({}))
    
    try:
        todo=Todo.objects.get(id=todo_id)
        todo.delete()
        return cros_response(JsonResponse({'success':True,'message':'Deleted!'}))
    except Todo.DoesNotExist:
        return cros_response(JsonResponse({'error':'Todo not Found'}, status=404))    