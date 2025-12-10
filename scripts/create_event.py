from core.models import Event
from django.contrib.auth.models import User
from datetime import datetime

user = User.objects.get(username='sachinpatel')

event = Event.objects.create(
    title="Test Event",
    description="Ye ek test event hai",
    location="Ahmedabad",
    datetime=datetime(2025, 12, 15, 10, 0),
    organizer=user
)

print("Created:", event)
print("All events:", Event.objects.all())
