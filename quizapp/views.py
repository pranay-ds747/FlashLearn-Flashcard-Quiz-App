import random
from django.shortcuts import render, redirect, get_object_or_404
from .models import Flashcard, StudentProfile, QuizResult

def home(request):
    flashcards = Flashcard.objects.all()
    total_flashcards = flashcards.count()

    profile, created = StudentProfile.objects.get_or_create(id=1)

    # Add new flashcard
    if request.method == 'POST' and request.POST.get('form_type') == 'flashcard':
        question = request.POST.get('question')
        answer = request.POST.get('answer')
        category = request.POST.get('category')

        Flashcard.objects.create(
            question=question,
            answer=answer,
            category=category
        )
        return redirect('home')

    # Update student profile
    if request.method == 'POST':
        profile.name = request.POST.get('name', profile.name)
        profile.course = request.POST.get('course', profile.course)
        profile.branch = request.POST.get('branch', profile.branch)
        profile.year = request.POST.get('year', profile.year)
        profile.save()
        return redirect('home')

    # Dashboard statistics
    quiz_results = QuizResult.objects.all()
    total_quizzes = quiz_results.count()

    average_score = 0
    best_score = 0

    if total_quizzes > 0:
        average_score = round(
            sum(result.percentage for result in quiz_results) / total_quizzes
        )
        best_score = max(result.percentage for result in quiz_results)

    return render(request, 'quizapp/home.html', {
        'flashcards': flashcards,
        'profile': profile,
        'total_flashcards': total_flashcards,
        'total_quizzes': total_quizzes,
        'average_score': average_score,
        'best_score': best_score
    })

# Edit flashcard
def edit_flashcard(request, id):
    card = get_object_or_404(Flashcard, id=id)

    if request.method == 'POST':
        card.question = request.POST.get('question')
        card.answer = request.POST.get('answer')
        card.category = request.POST.get('category')
        card.save()
        return redirect('home')

    return render(request, 'quizapp/edit_flashcard.html', {
        'card': card
    })


# Delete flashcard
def delete_flashcard(request, id):
    if request.method == 'POST':
        card = get_object_or_404(Flashcard, id=id)
        card.delete()

    return redirect('home')



# Quiz Mode
def quiz(request):
    flashcards = list(Flashcard.objects.all())

    if request.method == 'POST':
        correct_answers = request.session.get('quiz_answers', {})
        score = 0

        for question_number, correct_answer in correct_answers.items():
            selected_answer = request.POST.get(question_number)

            if selected_answer == correct_answer:
                score += 1

        request.session.pop('quiz_answers', None)

        total = len(correct_answers)
        percentage = round((score / total) * 100) if total > 0 else 0

        if percentage >= 90:
            feedback = "Excellent! 🏆"
        elif percentage >= 70:
            feedback = "Great Job! 👏"
        elif percentage >= 40:
            feedback = "Good Effort! 👍"
        else:
            feedback = "Keep Practising! 💪"

        # Save quiz history
        QuizResult.objects.create(
            score=score,
            total_questions=total,
            percentage=percentage,
            feedback=feedback
        )

        return render(request, 'quizapp/quiz.html', {
            'result': True,
            'score': score,
            'total': total,
            'percentage': percentage,
            'feedback': feedback
        })

    random.shuffle(flashcards)

    questions = []

    for card in flashcards:
        wrong_answers = [
            other.answer
            for other in flashcards
            if other.id != card.id
        ]

        options = wrong_answers + [card.answer]
        random.shuffle(options)

        questions.append({
            'question': card.question,
            'options': options,
        })

    request.session['quiz_answers'] = {
        f'question_{i}': card.answer
        for i, card in enumerate(flashcards)
    }

    return render(request, 'quizapp/quiz.html', {
        'questions': questions
    })
# Quiz History
def quiz_history(request):
    results = QuizResult.objects.all().order_by('-date_taken')

    return render(request, 'quizapp/quiz_history.html', {
        'results': results
    })
