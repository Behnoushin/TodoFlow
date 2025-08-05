from django.urls import path
from .views import (
    TaskListCreateView,
    TaskRetrieveUpdateDestroyView, 
    CategoryListCreateView, 
    CategoryDeleteView,
    CommentListView,
    CommentCreateView,
    TagListCreateView
)

urlpatterns = [
    #category urls
    path('categories/', CategoryListCreateView.as_view(), name='category-list-create'),
    path('categories/<int:pk>/delete/', CategoryDeleteView.as_view(), name='category-delete'),
    
    #tag url
    path('tags/', TagListCreateView.as_view(), name='tag-list-create'),

    #task urls
    path('tasks/', TaskListCreateView.as_view(), name='task-list-create'),
    path('tasks/<int:pk>/', TaskRetrieveUpdateDestroyView.as_view(), name='task-retrieve-update-delete'),
    
    #comment urls
    path('<int:task_id>/comments/', CommentListView.as_view(), name='comment-list'),
    path('comments/create/', CommentCreateView.as_view(), name='comment-create'),

]
