# add_test_data.py

import os
import django
from random import choice, randint
from decimal import Decimal
from django.utils.timezone import make_aware
from datetime import datetime, timedelta

# 1. Django muhitini sozlash
os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")  # ← to'g'ri bo'lsa
django.setup()

# 2. Modellarni import qilish
from pr1.models import RoomType, RoomSize, Employee, Room, User, Deal

# 3. RoomType larni yaratish
room_types = [
    RoomType.objects.create(title=f"Room Type {i}")
    for i in range(1, 6)
]

# 4. RoomSize larni yaratish
room_sizes = [
    RoomSize.objects.create(title=f"Size {i}", dic=f"Description {i}")
    for i in range(1, 6)
]

# 5. Employee larni yaratish
employees = [
    Employee.objects.create(
        name=f"Employee{i}",
        surname=f"Surname{i}",
        seria_id=f"AA{i:04d}",
        address=f"Tashkent, street {i}",
        email=f"employee{i}@hotel.com",
        phone=f"+99890123{i:03d}"
    )
    for i in range(1, 6)
]

# 6. Room larni yaratish
rooms = [
    Room.objects.create(
        title=f"Room {i}",
        id_room_size=choice(room_sizes),
        price=Decimal(randint(100, 500)),
        id_room_type=choice(room_types),
        id_employee=choice(employees),
        is_activ=choice([True, False])
    )
    for i in range(1, 11)
]

# 7. User larni yaratish
users = [
    User.objects.create(
        name=f"User{i}",
        surname=f"Surname{i}",
        seria_id=f"BB{i:04d}",
        phone=f"+99890999{i:03d}",
        is_activ=choice([True, False])
    )
    for i in range(1, 6)
]

# 8. Deal larni yaratish
for i in range(10):
    user = choice(users)
    room = choice(rooms)
    start = make_aware(datetime.now() + timedelta(days=randint(1, 5)))
    end = start + timedelta(days=randint(1, 7))

    Deal.objects.create(
        id_user=user,
        id_room=room,
        start_time=start,
        end_time=end
    )

print("Test ma'lumotlar muvaffaqiyatli qo‘shildi.")
