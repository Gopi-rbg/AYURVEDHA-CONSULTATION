from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login, authenticate, logout
from django.contrib.auth.decorators import login_required
from .forms import UserRegistrationForm, DoctorRegistrationForm, AppointmentForm, QuestionForm, AnswerForm
from .models import Doctor, Appointment, Question, Answer
from django.contrib import messages

def home(request):
    doctors = Doctor.objects.all()[:3]
    questions = Question.objects.all().order_by('-created_at')[:3]
    remedy_list = []
    disclaimer = "This is not a medical diagnosis; please consult a qualified practitioner for personalized advice."

    # simple placeholder logic for ayurvedic-style suggestions
    if request.method == 'POST':
        symptoms = request.POST.get('symptoms', '').strip()
        if symptoms:
            text = symptoms.lower()
            if 'headache' in text:
                # Ayurvedic guidance: oil massage, calming environment
                remedy_list = [
                    "Gently massage your temples with warm sesame oil",
                    "Rest in a calm, dark room",
                    "Sip warm water infused with a pinch of ground coriander",
                ]
            elif 'cold' in text or 'flu' in text:
                remedy_list = [
                    "Drink warm water boiled with turmeric, black pepper and jaggery",
                    "Inhale steam from hot water with eucalyptus or fresh ginger",
                ]
            elif 'stomach' in text or 'digestion' in text:
                remedy_list = [
                    "Sip warm ginger tea with cumin and fennel after meals",
                    "Avoid heavy, oily foods",
                    "Consider a dose of triphala before bedtime",
                ]
            else:
                remedy_list = []
    return render(request, 'consultation/home.html', {
        'doctors': doctors,
        'questions': questions,
        'remedy_list': remedy_list,
        'disclaimer': disclaimer,
    })


def about(request):
    return render(request, 'consultation/about.html')


def doctor_detail(request, doctor_id):
    doctor = get_object_or_404(Doctor, id=doctor_id)
    return render(request, 'consultation/doctor_detail.html', {'doctor': doctor})

def register(request):
    if request.method == 'POST':
        form = UserRegistrationForm(request.POST)
        if form.is_valid():
            user = form.save(commit=False)
            user.set_password(form.cleaned_data['password'])
            user.save()
            login(request, user)
            messages.success(request, "Registration successful!")
            return redirect('home')
    else:
        form = UserRegistrationForm()
    return render(request, 'consultation/register.html', {'form': form})

@login_required
def doctor_register(request):
    if hasattr(request.user, 'doctor'):
        return redirect('home')
    if request.method == 'POST':
        form = DoctorRegistrationForm(request.POST)
        if form.is_valid():
            doctor = form.save(commit=False)
            doctor.user = request.user
            doctor.save()
            messages.success(request, "You are now registered as a Doctor!")
            return redirect('home')
    else:
        form = DoctorRegistrationForm()
    return render(request, 'consultation/doctor_register.html', {'form': form})

def doctor_list(request):
    doctors = Doctor.objects.all()
    return render(request, 'consultation/doctor_list.html', {'doctors': doctors})

@login_required
def book_appointment(request, doctor_id):
    doctor = get_object_or_404(Doctor, id=doctor_id)
    if request.method == 'POST':
        form = AppointmentForm(request.POST)
        if form.is_valid():
            appointment = form.save(commit=False)
            appointment.doctor = doctor
            appointment.patient = request.user
            appointment.save()
            messages.success(request, "Appointment booked successfully!")
            return redirect('my_appointments')
    else:
        form = AppointmentForm()
    return render(request, 'consultation/book_appointment.html', {'form': form, 'doctor': doctor})

@login_required
def my_appointments(request):
    appointments = Appointment.objects.filter(patient=request.user)
    doctor_appointments = None
    if hasattr(request.user, 'doctor'):
        doctor_appointments = Appointment.objects.filter(doctor=request.user.doctor)
    return render(request, 'consultation/my_appointments.html', {
        'appointments': appointments,
        'doctor_appointments': doctor_appointments
    })

def question_list(request):
    questions = Question.objects.all().order_by('-created_at')
    return render(request, 'consultation/question_list.html', {'questions': questions})

@login_required
def ask_question(request):
    if request.method == 'POST':
        form = QuestionForm(request.POST)
        if form.is_valid():
            question = form.save(commit=False)
            question.user = request.user
            question.save()
            return redirect('question_list')
    else:
        form = QuestionForm()
    return render(request, 'consultation/ask_question.html', {'form': form})

def question_detail(request, pk):
    question = get_object_or_404(Question, pk=pk)
    answers = question.answers.all().order_by('-is_doctor_answer', '-created_at')
    form = AnswerForm()
    if request.method == 'POST' and request.user.is_authenticated:
        form = AnswerForm(request.POST)
        if form.is_valid():
            answer = form.save(commit=False)
            answer.question = question
            answer.user = request.user
            if hasattr(request.user, 'doctor'):
                answer.is_doctor_answer = True
            answer.save()
            return redirect('question_detail', pk=pk)
    return render(request, 'consultation/question_detail.html', {
        'question': question,
        'answers': answers,
        'form': form
    })
