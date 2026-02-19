from urllib import request

from django.shortcuts import render

# Create your views here.
def index(request):
    return render(request,'learner/index.html')
def about(request):
    return render(request,'learner/about.html')
def contact(request):
    return render(request,'learner/contact.html')
def course(request):
    return render(request,'learner/course.html')
def blog(request):
    return render(request,'learner/blog.html')
def blog_details(request):
    return render(request,'learner/blog_details.html')
def enroll(request):
    return render(request,'learner/enroll.html')
def events(request):
    return render(request,'learner/events.html')
def instructor(request):
    return render(request,'learner/instructor.html')
def instructor_profile(request):
    return render(request,'learner/instructor_profile.html')
def pricing(request):
    return render(request,'learner/pricing.html')
def privacy(request):
    return render(request,'learner/privacy.html')
def starter(request):
    return render(request,'learner/starter.html')
def terms(request):
    return render(request,'learner/terms.html')
