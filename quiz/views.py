from django.conf import settings
from django.contrib import messages
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from django.utils import timezone
from django.http import HttpResponse
import random
import string

from .forms import QuizForm, QuestionForm, OptionForm
from .models import Option, Question, Quiz, Attempt

def generate_quiz_code():
    return ''.join(random.choices(string.ascii_uppercase + string.digits, k=6))

@login_required
def create_quiz(request):
    if request.user.role != 'teacher':
        return redirect('student_dashboard')

    if request.method == "POST":
        form = QuizForm(request.POST)
        if form.is_valid():
            quiz = form.save(commit=False)
            quiz.created_by = request.user
            quiz.save()
            return redirect('add_question', quiz_id=quiz.id)
    else:
        form = QuizForm()

    return render(request, 'quiz/create_quiz.html', {'form': form})

@login_required
def add_question(request, quiz_id):
    if request.user.role != 'teacher':
        return redirect('student_dashboard')

    quiz = get_object_or_404(Quiz, id=quiz_id, created_by=request.user)

    if request.method == "POST":
        question_text = (request.POST.get("question_text") or "").strip()
        marks_raw = request.POST.get("marks")
        correct_raw = request.POST.get("correct_option")

        try:
            marks = int(marks_raw)
            correct_index = int(correct_raw)
        except (TypeError, ValueError):
            marks = None
            correct_index = None

        options = [
            (request.POST.get("option1") or "").strip(),
            (request.POST.get("option2") or "").strip(),
            (request.POST.get("option3") or "").strip(),
            (request.POST.get("option4") or "").strip(),
        ]

        if (
            not question_text
            or marks is None
            or marks < 1
            or correct_index is None
            or not (0 <= correct_index < len(options))
            or not options[correct_index]
            or sum(1 for opt in options if opt) < 2
        ):
            return render(request, "quiz/add_question.html", {
                "quiz": quiz,
                "error": "Provide question text, valid marks (>= 1), at least two options, and a non-empty correct option."
            })

        question = Question.objects.create(
            quiz=quiz,
            text=question_text,
            marks=marks
        )

        for i, option_text in enumerate(options):
            if option_text:
                Option.objects.create(
                    question=question,
                    text=option_text,
                    is_correct=(i == correct_index)
                )

        messages.success(request, "Question added successfully!")
        return redirect("add_question", quiz_id=quiz.id)

    return render(request, "quiz/add_question.html", {"quiz": quiz})

@login_required
def add_option(request):
    if request.user.role != 'teacher':
        return redirect('student_dashboard')

    if request.method == "POST":
        form = OptionForm(request.POST)
        form.fields['question'].queryset = Question.objects.filter(quiz__created_by=request.user)
        if form.is_valid():
            form.save()
            messages.success(request, "Option added successfully!")
            return redirect('teacher_dashboard')
    else:
        form = OptionForm()
        form.fields['question'].queryset = Question.objects.filter(quiz__created_by=request.user)
    return render(request, 'add_option.html', {'form': form})

@login_required
def publish_quiz(request, quiz_id):
    if request.user.role != 'teacher':
        return redirect('student_dashboard')

    quiz = get_object_or_404(Quiz, id=quiz_id, created_by=request.user)
    quiz.is_published = True
    quiz.save()
    messages.success(request, f"Quiz '{quiz.title}' published successfully!")
    return redirect('teacher_dashboard')

@login_required
def view_attempts(request):
    if request.user.role != 'teacher':
        return redirect('student_dashboard')

    attempts = Attempt.objects.filter(
        quiz__created_by=request.user
    ).select_related('student', 'quiz').order_by('-submitted_at')
    return render(request, 'quiz/view_attempts.html', {'attempts': attempts})

@login_required
def download_pdf(request):
    if request.user.role != 'teacher':
        return redirect('student_dashboard')

    from reportlab.pdfgen import canvas

    attempts = Attempt.objects.filter(quiz__created_by=request.user).select_related('student', 'quiz')
    response = HttpResponse(content_type='application/pdf')
    response['Content-Disposition'] = 'attachment; filename="results.pdf"'
    p = canvas.Canvas(response)
    y = 800
    p.drawString(100, y, "Quiz Results Summary")
    y -= 30
    for attempt in attempts:
        text = f"{attempt.student.username} - {attempt.quiz.title} - Score: {attempt.score}/{attempt.total_marks}"
        p.drawString(50, y, text)
        y -= 20
        if y < 50:
            p.showPage()
            y = 800
    p.save()
    return response

@login_required
def enter_quiz_code(request):
    if request.user.role != 'student':
        return redirect('teacher_dashboard')

    if request.method == "POST":
        code = request.POST.get('quiz_code', '').strip().upper()
        quiz = Quiz.objects.filter(quiz_code=code, is_published=True).first()

        if quiz:
            return redirect('attempt_quiz', quiz_id=quiz.id)
        else:
            return render(request, 'quiz/enter_code.html', {
                'error': 'Invalid or Unpublished Quiz Code'
            })

    return render(request, 'quiz/enter_code.html')

@login_required
def attempt_quiz(request, quiz_id):
    if request.user.role != 'student':
        return redirect('teacher_dashboard')

    quiz = get_object_or_404(Quiz, id=quiz_id, is_published=True)

    if Attempt.objects.filter(quiz=quiz, student=request.user).exists():
        messages.error(request, 'You have already attempted this quiz.')
        return redirect('student_dashboard')

    questions = Question.objects.filter(quiz=quiz).prefetch_related('options')

    if request.method == "POST":
        score = 0
        total_marks = 0

        for question in questions:
            total_marks += question.marks
            selected_option_id = request.POST.get(str(question.id))

            if selected_option_id:
                try:
                    option = Option.objects.get(id=selected_option_id, question=question)
                    if option.is_correct:
                        score += question.marks
                    else:
                        score -= quiz.negative_marking
                except Option.DoesNotExist:
                    pass

        score = max(0, score)
        percentage = round((score / total_marks) * 100, 2) if total_marks > 0 else 0
        attempt = Attempt.objects.create(
            quiz=quiz,
            student=request.user,
            score=score,
            total_marks=total_marks,
            percentage=percentage
        )

        # Recalculate ranks for this quiz
        attempts = Attempt.objects.filter(quiz=quiz).order_by('-score', 'submitted_at')
        for index, attempt_obj in enumerate(attempts):
            attempt_obj.rank = index + 1
            attempt_obj.save()

        return redirect(f'/student/?show_result={attempt.id}')

    return render(request, 'take_quiz.html', {
        'quiz': quiz,
        'questions': questions
    })

@login_required
def view_result(request, attempt_id):
    attempt = get_object_or_404(Attempt, id=attempt_id)
    if attempt.student != request.user and attempt.quiz.created_by != request.user:
        return redirect('student_dashboard' if request.user.role == 'student' else 'teacher_dashboard')
    return render(request, 'accounts/result.html', {
        'attempt': attempt
    })

@login_required
def past_attempts(request):
    attempts = Attempt.objects.filter(student=request.user).order_by('-submitted_at')
    return render(request, 'quiz/past_attempts.html', {
        'attempts': attempts
    })

@login_required
def available_quizzes(request):
    quizzes = Quiz.objects.filter(is_published=True)
    attempted_quiz_ids = Attempt.objects.filter(student=request.user).values_list('quiz_id', flat=True)
    return render(request, 'available_quizzes.html', {
        'quizzes': quizzes,
        'attempted_quiz_ids': attempted_quiz_ids
    })

@login_required
def join_quiz(request):
    if request.method == "POST":
        code = request.POST.get("quiz_code", "").strip().upper()
        try:
            quiz = Quiz.objects.get(quiz_code=code, is_published=True)
            return redirect('attempt_quiz', quiz_id=quiz.id)
        except Quiz.DoesNotExist:
            messages.error(request, f"Invalid or Unpublished Quiz Code: {code}")
            return redirect('student_dashboard')
    return redirect('student_dashboard')
