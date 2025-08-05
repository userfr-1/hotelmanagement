from django.shortcuts import render,redirect,get_object_or_404
from .models import *
from .forms import UserForm,RoomForm,EmployeeForm,DealForm,RoomTypeForm,RoomSizeForm

def home(request):
    context = {
        'users': User.objects.all(),
        'rooms': Room.objects.all(),
        'roomtypes': RoomType.objects.all(),
        'roomsizes': RoomSize.objects.all(),
        'employees': Employee.objects.all(),
        'deals': Deal.objects.all(),
    }
    return render(request, 'index.html', context)

# --- User ---
def user_list(request):
    users = User.objects.all()
    return render(request, 'user/index.html', {'users': users})

def user_detail(request, pk):
    user = get_object_or_404(User, pk=pk)
    return render(request, 'user/detail.html', {'user': user})

def user_add(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = UserForm()
    return render(request, 'user/form.html', {'form': form, 'action': 'Add'})

def user_update(request, pk):
    user = get_object_or_404(User, pk=pk)
    if request.method == 'POST':
        form = UserForm(request.POST, instance=user)
        if form.is_valid():
            form.save()
            return redirect('user_detail', pk=pk)
    else:
        form = UserForm(instance=user)
    return render(request, 'user/form.html', {'form': form, 'action': 'Update'})

def user_delete(request, pk):
    user = get_object_or_404(User, pk=pk)
    if request.method == 'POST':
        user.delete()
        return redirect('home')
    return render(request, 'user/confirm_delete.html', {'user': user})

# Room ro'yxati
def room_list(request):
    rooms = Room.objects.all()
    return render(request, 'room/index.html', {'rooms': rooms})


def room_detail(request, pk):
    room = get_object_or_404(Room, pk=pk)
    return render(request, 'room/detail.html', {'room': room})


def room_add(request):
    if request.method == 'POST':
        form = RoomForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('room_list')
    else:
        form = RoomForm()
    return render(request, 'room/form.html', {'form': form})


def room_update(request, pk):
    room = get_object_or_404(Room, pk=pk)
    if request.method == 'POST':
        form = RoomForm(request.POST, instance=room)
        if form.is_valid():
            form.save()
            return redirect('room_detail', pk=pk)
    else:
        form = RoomForm(instance=room)
    return render(request, 'room/form.html', {'form': form})

def room_delete(request, pk):
    room = get_object_or_404(Room, pk=pk)
    if request.method == 'POST':
        room.delete()
        return redirect('home')
    return render(request, 'room/confirm_delete.html', {'room': room})

#Xodimlar
def employee_list(request):
    employees = Employee.objects.all()
    return render(request, 'employee/index.html', {'employees': employees})

def employee_detail(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    return render(request, 'employee/detail.html', {'employee': employee})

def employee_add(request):
    if request.method == 'POST':
        form = EmployeeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('index')  # yoki 'employee_list'
    else:
        form = EmployeeForm()
    return render(request, 'employee/form.html', {'form': form})

def employee_update(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    if request.method == 'POST':
        form = EmployeeForm(request.POST, instance=employee)
        if form.is_valid():
            form.save()
            return redirect('employee_detail', pk=pk)
    else:
        form = EmployeeForm(instance=employee)
    return render(request, 'employee/form.html', {'form': form})

def employee_delete(request, pk):
    employee = get_object_or_404(Employee, pk=pk)
    employee.delete()
    return redirect('home')

#deal
def deal_list(request):
    deals = Deal.objects.all()
    return render(request, 'deal/index.html', {'deals': deals})

def deal_detail(request, pk):
    deal = Deal.objects.get(pk=pk)
    return render(request, 'deal/detail.html', {'deal': deal})

def deal_add(request):
    if request.method == 'POST':
        form = DealForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = DealForm()
    return render(request, 'deal/form.html', {'form': form})

def deal_update(request, pk):
    deal = Deal.objects.get(pk=pk)
    if request.method == 'POST':
        form = DealForm(request.POST, instance=deal)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = DealForm(instance=deal)
    return render(request, 'deal/form.html', {'form': form})

def deal_delete(request, pk):
    deal = Deal.objects.get(pk=pk)
    if request.method == 'POST':
        deal.delete()
        return redirect('home')
    return render(request, 'deal/confirm_delete.html', {'deal': deal})

#Roomtype

def roomtype_detail(request, pk):
    roomtype = get_object_or_404(RoomType, pk=pk)
    return render(request, 'roomtype/detail.html', {'roomtype': roomtype})

def roomtype_add(request):
    if request.method == 'POST':
        form = RoomTypeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = RoomTypeForm()
    return render(request, 'roomtype/form.html', {'form': form})

def roomtype_update(request, pk):
    roomtype = get_object_or_404(RoomType, pk=pk)
    if request.method == 'POST':
        form = RoomTypeForm(request.POST, instance=roomtype)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = RoomTypeForm(instance=roomtype)
    return render(request, 'roomtype/form.html', {'form': form})

def roomtype_delete(request, pk):
    roomtype = get_object_or_404(RoomType, pk=pk)
    if request.method == 'POST':
        roomtype.delete()
        return redirect('home')
    return render(request, 'roomtype/confirm_delete.html', {'roomtype': roomtype})

#RoomSize
def roomsize_detail(request, pk):
    roomsize = get_object_or_404(RoomSize, pk=pk)
    return render(request, 'roomsize/detail.html', {'roomsize': roomsize})

def roomsize_add(request):
    if request.method == 'POST':
        form = RoomSizeForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = RoomSizeForm()
    return render(request, 'roomsize/form.html', {'form': form})

def roomsize_update(request, pk):
    roomsize = get_object_or_404(RoomSize, pk=pk)
    if request.method == 'POST':
        form = RoomSizeForm(request.POST, instance=roomsize)
        if form.is_valid():
            form.save()
            return redirect('home')
    else:
        form = RoomSizeForm(instance=roomsize)
    return render(request, 'roomsize/form.html', {'form': form})

def roomsize_delete(request, pk):
    roomsize = get_object_or_404(RoomSize, pk=pk)
    if request.method == 'POST':
        roomsize.delete()
        return redirect('home')
    return render(request, 'roomsize/confirm_delete.html', {'roomsize': roomsize})
