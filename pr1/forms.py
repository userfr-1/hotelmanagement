from django import forms
from .models import User,Room,Employee,Deal,RoomType,RoomSize

class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = '__all__'


class RoomForm(forms.ModelForm):
    class Meta:
        model = Room
        fields = '__all__'


class EmployeeForm(forms.ModelForm):
    class Meta:
        model = Employee
        fields = '__all__'

class DealForm(forms.ModelForm):
    class Meta:
        model = Deal
        fields = '__all__'


class RoomTypeForm(forms.ModelForm):
    class Meta:
        model = RoomType
        fields = '__all__'



class RoomSizeForm(forms.ModelForm):
    class Meta:
        model = RoomSize
        fields = ['title', 'dic']