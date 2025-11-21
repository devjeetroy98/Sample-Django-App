from django.urls import path

from . import views

urlpatterns = [
    path("", views.index, name="index"),
    
    path("health/", views.getHealthStatus, name="get_health_status"),
    path("todos/", views.getAllTodos, name="get_all_todos"),
    path("todos/<int:author_id>/", views.getAllTodosByAuthor, name="get_all_todos_by_author"),
    path("todo/<int:author_id>/<int:post_id>/", views.getOneTodo, name="get_one_todo"),
    path("author/create/", views.createAuthor, name="create_author"),
    path("todo/create/", views.createTodo, name="create_todo"),
    path("todo/update/<int:todo_id>/", views.updateTodo, name="update_todo"),

    path("page/create_todo/", views.renderTodoCreatePage, name="render_todo_create_page"),
    path("page/read_todos/", views.renderTodoReadPage, name="render_todo_read_page"),
]