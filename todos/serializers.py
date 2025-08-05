# -------------------  DRF imports   ------------------------
from rest_framework import serializers
# -------------------   Apps imports ------------------------
from .models import Category, Task, Comment, Tag
from utility.serializers import BaseSerializer

##################################################################################
#                            Category serializers                                #
##################################################################################

class CategorySerializer(BaseSerializer):
    class Meta:
        model = Category
        fields = '__all__'
        read_only_fields = ('id', 'user', 'created_at', 'updated_at', 'is_deleted')

##################################################################################
#                              Tag serializers                                   #
##################################################################################

class TagSerializer(BaseSerializer):
    class Meta:
        model = Tag
        fields = ['id', 'name']

##################################################################################
#                               Task serializers                                 #
##################################################################################

class TaskSerializer(BaseSerializer):
    tags = TagSerializer(many=True, read_only=True)
    tag_ids = serializers.PrimaryKeyRelatedField(
        queryset=Tag.objects.all(),
        many=True,
        write_only=True,
        required=False
    )

    class Meta:
        model = Task
        fields = "__all__"
        read_only_fields = ('id', 'user', 'created_at', 'updated_at', 'is_deleted')

    def create(self, validated_data):
        tag_ids = validated_data.pop('tag_ids', [])
        task = super().create(validated_data)
        task.tags.set(tag_ids)
        return task

    def update(self, instance, validated_data):
        tag_ids = validated_data.pop('tag_ids', None)
        task = super().update(instance, validated_data)
        if tag_ids is not None:
            task.tags.set(tag_ids)
        return task

##################################################################################
#                             Comment serializers                                #
##################################################################################

class CommentSerializer(BaseSerializer):
    class Meta:
        model = Comment
        fields = '__all__'
        read_only_fields = ('id', 'user', 'created_at', 'updated_at', 'is_deleted')
