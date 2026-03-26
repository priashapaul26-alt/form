from django.shortcuts import redirect, render
from django.http import HttpResponse
    

# Create your views here.
feedback_list = []
def feedback(request):
    global feedback_list
    if request.method == "POST":
        name = request.POST.get('name')
        course = request.POST.get('course')
        email = request.POST.get('email')
        feedback= request.POST.get('feedback')
        feedback_list.append({'name': name, 'course': course, 'email': email, 'feedback': feedback})
    return render(request, 'feedback.html', {'feedback_list': feedback_list})
def delete_feedback(request, index):
    global feedback_list
    feedback_list.pop(index)
    return redirect('feedback')

