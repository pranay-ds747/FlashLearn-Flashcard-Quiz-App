from django.urls import path
from . import views

urlpatterns = [
    path('', views.home, name='home'),
    path('edit-flashcard/<int:id>/', views.edit_flashcard, name='edit_flashcard'),
    path('delete-flashcard/<int:id>/', views.delete_flashcard, name='delete_flashcard'),
    path('quiz/', views.quiz, name='quiz'),
    path('history/', views.quiz_history, name='quiz_history'),
]
