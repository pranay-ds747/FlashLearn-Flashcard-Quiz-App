from django.db import models


class Flashcard(models.Model):
    question = models.CharField(max_length=500)
    answer = models.TextField()
    category = models.CharField(max_length=100, default="General")
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.question
    
class StudentProfile(models.Model):
    name = models.CharField(max_length=100, default="Student Account")
    course = models.CharField(max_length=100, default="B.Tech")
    branch = models.CharField(max_length=100, default="Data Science")
    year = models.CharField(max_length=50, default="4th Year")

    def __str__(self):
        return self.name
    
class QuizResult(models.Model):
    score = models.IntegerField()
    total_questions = models.IntegerField()
    percentage = models.FloatField()
    feedback = models.CharField(max_length=100)
    date_taken = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Quiz Result - {self.percentage}%"