import datetime
from django.shortcuts import get_object_or_404, redirect, render
from .models import register,bookings
from library.models import book
from django.contrib import messages
from library import views


# Create your views here.
def studentregister(request):
    if request.method=='POST':
        name=request.POST['name']
        age=request.POST['age']
        gender=request.POST['gender']
        pfp=request.FILES['pfp']
        address=request.POST['address']
        username=request.POST['username']
        password=request.POST['password']
        user=register.objects.create(name=name,age=age,gender=gender,pfp=pfp,address=address,username=username,password=password)
        user.save()
    return render(request, 'student/student.html')


def studenthome(request):
    return render(request,"student/studenthome.html")

def viewbooks(request):
    n=book.objects.all()
    return render(request,'student/viewbooks.html',{'n':n})

def viewprof(request):
    n=register.objects.filter(id=request.session['id'])
    return render(request,'student/viewprof.html',{'h':n})

def editprof(request,id):
    if request.method =="POST":
        n=get_object_or_404(register,id=request.session['id']) 
        name=request.POST['name']
        age=request.POST['age']
        gender=request.POST['gender']
        pfp=request.FILES['pfp']
        address=request.POST['address']
        username=request.POST['username']
        password=request.POST['password']
        n.name=name
        n.age=age
        n.gender=gender
        n.pfp=pfp
        n.address=address
        n.username=username
        n.password=password
        n.save()
        return redirect("viewprof")
    n=register.objects.filter(id=request.session['id'])
    m={'x':n}
    return render (request,'student/editprof.html',m)

def booking(request, id):
   book1=book.objects.filter(id=id)
   student_id=request.session['id']
   booking_date=datetime.datetime.now()
   number=book1[0].num_of_cpy
   if number==0:
       messages.info(request,"book not available")
       return redirect(booking)
   else:
       ab=bookings.objects.create(book_id_id=id,student_id_id=student_id,booking_date=booking_date,return_date="null")
       ab.save()
       quantity=number-1
       book1.update(num_of_cpy=quantity)
       messages.info(request,"booking")
       return redirect (viewbooks)
   
def viewbooking(request):
    std=request.session['id']
    ab=bookings.objects.filter(student_id_id=std,status="Pending")
    return render(request,'student/viewbooking.html',{'n':ab})
    

def returnbook(request, id):
    ret_book = get_object_or_404(bookings, id=id, student_id_id=request.session['id'], status="Pending")
    ret_book.return_date = datetime.datetime.now()
    ret_book.status = "Returned"
    ret_book.save()
    messages.success(request, "Book returned successfully.")
    return redirect('viewbooking')

def reset(request):
    if request.method == 'POST':
        old_pass=request.POST['old_pass']
        new_pass=request.POST['new_pass']
        confirm_pass=request.POST['confirm_pass']
        if new_pass==confirm_pass:
            data=register.objects.filter(password=old_pass)
            messages.info(request,"old password incorrect ")
            if data.count()>0:
                register.objects.filter(id=data[0].id).update(password=confirm_pass)
                messages.info(request,"password changed successfully...")
        else:
            messages.info(request,"incorrect password please try again..") 
            return redirect(studenthome) 
    return render(request, 'student/reset.html')