from django.http import HttpResponse
from .service import createAuthorService, createTodoService, updateTodoService, getAllTodosService, getAllTodosByAuthorService, getOneTodoService
import json


def index(request):
    """
    @title Index View
    @description Welcome endpoint that provides a greeting message for the Todo API
    @params request: HttpRequest - The HTTP request object
    @return HttpResponse - A welcome message
    """
    return HttpResponse("Welcome to the Todo API!")

def getHealthStatus(request):
    """
    @title Health Status Check
    @description Returns the current health status of the API
    @params request: HttpRequest - The HTTP request object
    @return HttpResponse - JSON response with status "OK" and status code 200
    """
    return HttpResponse(json.dumps({"status": "OK"}), content_type="application/json", status=200)

def getAllTodos(request):
    """
    @title Get All Todos
    @description Retrieves all todos from the database, limited to the 10 most recent
    @params request: HttpRequest - The HTTP request object (must be GET method)
    @return HttpResponse - JSON array of todos with their details and status code
             Returns 405 if method is not GET
    """

    if request.method != "GET":
        return HttpResponse("This endpoint only accepts GET requests.", status=405)
    
    todos = getAllTodosService()
    todos_list = [{ 
        "id": todo.id,
        "todo_title": todo.todo_title,
        "todo_description": todo.todo_description,
        "created_at": todo.created_at.isoformat(),
        "author": todo.author if todo.author else None
    } for todo in todos]
    return HttpResponse(json.dumps(todos_list), content_type="application/json", status=200)

def getAllTodosByAuthor(request, author_id):
    """
    @title Get All Todos by Author
    @description Retrieves all todos created by a specific author
    @params request: HttpRequest - The HTTP request object (must be GET method)
             author_id: int - The ID of the author to fetch todos for
    @return HttpResponse - JSON array of todos for the specified author or error response
             Returns 405 if method is not GET
    """
    
    if request.method != "GET":
        return HttpResponse("This endpoint only accepts GET requests.", status=405)
    
    todos = getAllTodosByAuthorService(author_id)
    todos_list = [{ 
        "id": todo.id,
        "todo_title": todo.todo_title,
        "todo_description": todo.todo_description,
        "created_at": todo.created_at.isoformat()
    } for todo in todos]

    return HttpResponse(json.dumps(todos_list), content_type="application/json", status=200)

def getOneTodo(request, author_id, post_id):
    """
    @title Get Single Todo by Author
    @description Retrieves a specific todo by its ID and verifies it belongs to the specified author
    @params request: HttpRequest - The HTTP request object (must be GET method)
             author_id: int - The ID of the author who owns the todo
             post_id: int - The ID of the todo to retrieve
    @return HttpResponse - JSON object containing todo details if found (200), 404 if not found,
             or 405 if method is not GET
    """
    
    if request.method != "GET":
        return HttpResponse("This endpoint only accepts GET requests.", status=405)
    
    todo = getOneTodoService(post_id, author_id)
    if todo:
        todo_data = {
            "id": todo.id,
            "todo_title": todo.todo_title,
            "todo_description": todo.todo_description,
            "created_at": todo.created_at.isoformat()
        }
        return HttpResponse(json.dumps(todo_data), content_type="application/json", status=200)
    else:
        return HttpResponse("Todo not found.", status=404)

def createAuthor(request):
    """
    @title Create Author
    @description Creates a new author with the provided author name
    @params request: HttpRequest - The HTTP request object containing JSON body with author_name
    @return HttpResponse - JSON object with created author's id and author_name (201),
             or error message with appropriate status code (400 for missing fields, 405 for wrong method)
    """
    if request.method == "POST":
        data = json.loads(request.body)
        author_name = data.get("author_name")
        if author_name:
            author = createAuthorService(author_name)
            return HttpResponse(json.dumps({"id": author.id, "author_name": author.author_name}), content_type="application/json", status=201)
        else:
            return HttpResponse("Author name is required.", status=400)
    return HttpResponse("This endpoint only accepts POST requests.", status=405)

def createTodo(request):
    """
    @title Create Todo
    @description Creates a new todo associated with a specific author
    @params request: HttpRequest - The HTTP request object containing JSON body with:
                     todo_title (str), todo_description (str), author_id (int)
    @return HttpResponse - JSON object with created todo details (201),
             or error message with appropriate status code (400 for missing fields, 404 for author not found, 405 for wrong method)
    """
    if request.method == "POST":
        data = json.loads(request.body)
        todo_title = data.get("todo_title")
        todo_description = data.get("todo_description")
        author_id = data.get("author_id")
        if todo_title and todo_description and author_id:
            todo = createTodoService(todo_title, todo_description, author_id)
            if todo:
                return HttpResponse(json.dumps({
                    "id": todo.id,
                    "todo_title": todo.todo_title,
                    "todo_description": todo.todo_description,
                    "created_at": todo.created_at.isoformat()
                }), content_type="application/json", status=201)
            else:
                return HttpResponse("Author not found.", status=404)
        else:
            return HttpResponse("All fields are required.", status=400)

def updateTodo(request, todo_id):
    """
    @title Update Todo
    @description Updates an existing todo's title and/or description
    @params request: HttpRequest - The HTTP request object containing JSON body with optional:
                     todo_title (str), todo_description (str)
             todo_id: int - The ID of the todo to update
    @return HttpResponse - JSON object with updated todo details (200),
             404 if todo not found, or 405 if method is not PUT
    """
    if request.method == "PUT":
        data = json.loads(request.body)
        todo_title = data.get("todo_title")
        todo_description = data.get("todo_description")
        todo = updateTodoService(todo_id, todo_title, todo_description)
        if todo:
            return HttpResponse(json.dumps({
                "id": todo.id,
                "todo_title": todo.todo_title,
                "todo_description": todo.todo_description,
                "created_at": todo.created_at.isoformat()
            }), content_type="application/json", status=200)
        else:
            return HttpResponse("Todo not found.", status=404)