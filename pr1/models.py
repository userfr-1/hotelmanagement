from django.db import models

class RoomType(models.Model):
    title = models.CharField(max_length=100)

    def __str__(self):
        return self.title


class RoomSize(models.Model):
    title = models.CharField(max_length=100)
    dic = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.title


class Employee(models.Model):
    name = models.CharField(max_length=100)
    surname = models.CharField(max_length=100)
    seria_id = models.CharField(max_length=20)
    address = models.TextField()
    email = models.EmailField()
    phone = models.CharField(max_length=20)

    def __str__(self):
        return f"{self.name} {self.surname}"


class Room(models.Model):
    title = models.CharField(max_length=100)
    id_room_size = models.ForeignKey(RoomSize, on_delete=models.CASCADE)
    price = models.DecimalField(max_digits=10, decimal_places=2)
    id_room_type = models.ForeignKey(RoomType, on_delete=models.CASCADE)
    id_employee = models.ForeignKey(Employee, on_delete=models.SET_NULL, null=True)
    is_activ = models.BooleanField(default=True)

    def __str__(self):
        return self.title


class User(models.Model):
    name = models.CharField(max_length=100)
    surname = models.CharField(max_length=100)
    seria_id = models.CharField(max_length=20)
    phone = models.CharField(max_length=20)
    is_activ = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.name} {self.surname}"


class Deal(models.Model):
    id_user = models.ForeignKey(User, on_delete=models.CASCADE)
    id_room = models.ForeignKey(Room, on_delete=models.CASCADE)
    start_time = models.DateTimeField()
    end_time = models.DateTimeField()

    def __str__(self):
        return f"Deal {self.id} - {self.id_user} - {self.id_room}"
