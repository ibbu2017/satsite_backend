from django.urls import path
from rest_framework.routers import SimpleRouter
from .views import QuestionViewSet, TagViewSet

router = SimpleRouter()

router.register('tags', TagViewSet, basename='tags')
router.register('question', QuestionViewSet, basename='questions')

urlpatterns = router.urls