from django.shortcuts import render

# Create your views here.
def ifcondition(request):
    d={'a':100}
    return render(request,'ifcondition.html',context=d)


def ifelsecondition(request):
    d={'a':100,'b':3000}
    return render(request,'ifelsecondition.html',context=d)

def ifelsecondition(request):
    d={'a':100,'b':3000}
    return render(request,'ifelsecondition.html',context=d)


def ifelifelse(request):
    d={'a':100,'b':3000 ,'c':200}
    return render(request,'ifelifelse.html',context=d)

def nestedif(request):
    d={'a':100,'b':3000 ,'c':200}
    return render(request,'nestedif.html',context=d)