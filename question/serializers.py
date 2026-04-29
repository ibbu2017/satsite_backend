from rest_framework import serializers
from .models import Question, Tag

class QuestionSerializer(serializers.ModelSerializer):
    class Meta:
        model = Question
        fields = ('tag', 'question', 'choices', 'answer')

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ('name', )

