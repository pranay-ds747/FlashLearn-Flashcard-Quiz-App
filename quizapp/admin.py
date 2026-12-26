from django.contrib import admin
from .models import Flashcard, QuizResult


@admin.register(Flashcard)
class FlashcardAdmin(admin.ModelAdmin):
    list_display = ('question', 'category', 'created_at')
    list_filter = ('category',)
    search_fields = ('question', 'answer')


@admin.register(QuizResult)
class QuizResultAdmin(admin.ModelAdmin):
    list_display = ('score', 'total_questions', 'percentage', 'feedback', 'date_taken')
    ordering = ('-date_taken',)