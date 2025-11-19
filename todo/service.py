from .models import Author, Todo

def createAuthorService(author_name):
    """
    @title Create Author Service
    @description Creates a new author in the database with the provided name
    @params author_name: str - The name of the author to create
    @return Author - The newly created Author object
    """
    author = Author(author_name=author_name)
    author.save()
    return author

def createTodoService(todo_title, todo_description, author_id):
    """
    @title Create Todo Service
    @description Creates a new todo and associates it with the specified author
    @params todo_title: str - The title of the todo
            todo_description: str - The description of the todo
            author_id: int - The ID of the author to associate with this todo
    @return Todo or None - The newly created Todo object if author exists, None if author not found
    """
    try:
        author = Author.objects.get(id=author_id)
    except Author.DoesNotExist:
        return None
    todo = Todo(todo_title=todo_title, todo_description=todo_description)
    todo.save()
    author.todos = todo
    author.save()
    return todo

def updateTodoService(todo_id, todo_title=None, todo_description=None):
    """
    @title Update Todo Service
    @description Updates an existing todo's title and/or description
    @params todo_id: int - The ID of the todo to update
            todo_title: str or None - The new title (optional, only updates if provided)
            todo_description: str or None - The new description (optional, only updates if provided)
    @return Todo or None - The updated Todo object if found, None if todo doesn't exist
    """
    try:
        todo = Todo.objects.get(id=todo_id)
    except Todo.DoesNotExist:
        return None
    if todo_title:
        todo.todo_title = todo_title
    if todo_description:
        todo.todo_description = todo_description
    todo.save()
    return todo

def getAllTodosService():
    """
    @title Get All Todos Service
    @description Retrieves all todos from the database ordered by most recent, limited to 10 results
    @params None
    @return list[Todo] - A list of up to 10 Todo objects with author information populated
    """
    todos = Todo.objects.all().order_by('-created_at')[:10]

    for todo in todos:
       try:
           author = Author.objects.get(todos=todo)
           todo.author = author.author_name
       except Author.DoesNotExist:
           todo.author = None

    return todos


def getAllTodosByAuthorService(author_id):
    """
    @title Get All Todos by Author Service
    @description Retrieves all todos created by a specific author, ordered by most recent
    @params author_id: int - The ID of the author
    @return list[Todo] - A list of Todo objects belonging to the author, or empty list if author not found
    """
    try:
        author = Author.objects.get(id=author_id)
    except Author.DoesNotExist:
        return []
    todos = Todo.objects.filter(author=author).order_by('-created_at')
    return todos


def getOneTodoService(todo_id, author_id=None):
    """
    @title Get Single Todo Service
    @description Retrieves a specific todo and optionally verifies it belongs to a specific author
    @params todo_id: int - The ID of the todo to retrieve
             author_id: int or None - The ID of the author (optional, used to verify ownership)
    @return Todo or None - The Todo object if found and author verification passes (if provided), None otherwise
    """
   
    try:
        todo = Todo.objects.get(id=todo_id)
        author = Author.objects.get(id=author_id) if author_id else None
        if author and todo and Author.objects.get(todos=todo).author_name == author.author_name:
            return todo
        else:
            return None
    except (Todo.DoesNotExist, Author.DoesNotExist):
        return None
    