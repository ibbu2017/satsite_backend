from django.shortcuts import render
from rest_framework import viewsets
from .models import Question, Tag
from .serializers import QuestionSerializer, TagSerializer
# Create your views here.

class TagViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Tag.objects.all()
    serializer_class = TagSerializer

class QuestionViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Question.objects.all()
    serializer_class = QuestionSerializer

