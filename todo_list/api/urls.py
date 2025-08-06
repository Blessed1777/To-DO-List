from django.urls import path
from . import views

urlpatterns = [
    path('taskcreate/', views.TaskCreate.as_view()),
    path('task/<int:pk>/', views.TaskRetrieveUpdateDestroy.as_view()),
    path('tasklist/', views.TaskList.as_view()),
]