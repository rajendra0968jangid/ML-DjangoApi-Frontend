from django.shortcuts import render
import pickle
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
model_path = os.path.join(BASE_DIR, 'model.pkl')

with open(model_path, 'rb') as file:
    model = pickle.load(file)


def home(request):
    result = None

    if request.method == 'POST':
        attendance = float(request.POST['attendance'])
        test_marks = float(request.POST['test_marks'])
        assignment_marks = float(request.POST['assignment_marks'])
        practical_marks = float(request.POST['practical_marks'])

        prediction = model.predict([[
            attendance,
            test_marks,
            assignment_marks,
            practical_marks
        ]])

        result = round(prediction[0], 2)

    return render(request, 'index.html', {'result': result})