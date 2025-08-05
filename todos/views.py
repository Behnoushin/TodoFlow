# -----------------  Django imports   ------------------------
from django.db import models
from django_filters.rest_framework import DjangoFilterBackend
# -------------------  DRF imports   ------------------------
from rest_framework import filters
from rest_framework import generics
from rest_framework.permissions import IsAuthenticated
# -------------------   Apps imports ------------------------
from .serializers import CategorySerializer, TaskSerializer, CommentSerializer, TagSerializer
from .models import Category, Task, Comment, Tag
from utility.views import BaseAPIView

##################################################################################
#                                Task Views                                      #
##################################################################################

class TaskListCreateView(BaseAPIView, generics.ListCreateAPIView):

    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_fields = ['is_done', 'category']
    search_fields = ['title', 'description']
    ordering_fields = ['created_at', 'updated_at']
    
    def get_queryset(self):
        user = self.request.user
        return Task.objects.filter(
            is_deleted=False,
            is_archived=False
        ).filter(
            models.Q(user=user) | models.Q(shared_with=user)
        )

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)


class TaskRetrieveUpdateDestroyView(BaseAPIView, generics.RetrieveUpdateDestroyAPIView):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        return Task.objects.filter(
            is_deleted=False
        ).filter(
            models.Q(user=user) | models.Q(shared_with=user)
        )

##################################################################################
#                             Category Views                                     #
##################################################################################

class CategoryListCreateView(BaseAPIView, generics.ListCreateAPIView):
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Category.objects.filter(user=self.request.user, is_deleted=False)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class CategoryDeleteView(BaseAPIView, generics.DestroyAPIView):
    serializer_class = CategorySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Category.objects.filter(user=self.request.user, is_deleted=False)

##################################################################################
#                              Comment Views                                     #
##################################################################################

class CommentCreateView(BaseAPIView, generics.CreateAPIView):
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class CommentListView(BaseAPIView, generics.ListAPIView):
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        task_id = self.kwargs['task_id']
        return Comment.objects.filter(task_id=task_id, is_deleted=False)

##################################################################################
#                                Tag Views                                       #
##################################################################################

class TagListCreateView(BaseAPIView, generics.ListCreateAPIView):
    serializer_class = TagSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Tag.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)

class ArchiveTaskView(BaseAPIView, generics.UpdateAPIView):
    serializer_class = TaskSerializer
    queryset = Task.objects.all()

    def patch(self, request, *args, **kwargs):
        task = self.get_object()
        task.is_archived = not task.is_archived
        task.save()
        return Response({'archived': task.is_archived}, status=200)
