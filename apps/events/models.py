from django.db import models


class Event(models.Model):
    EVENT_TYPE_CHOICES = [
        ("satsang", "Satsang"),
        ("katha", "Katha"),
        ("ekadashi", "Ekadashi"),
        ("other", "Other"),
    ]

    title = models.CharField(max_length=300)
    slug = models.SlugField(max_length=300, unique=True)
    description = models.TextField(blank=True)
    event_type = models.CharField(max_length=20, choices=EVENT_TYPE_CHOICES, default="satsang")
    date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    time = models.TimeField(blank=True, null=True)
    venue = models.CharField(max_length=500, blank=True)
    image = models.ImageField(upload_to="events/", blank=True, null=True)
    youtube_live_url = models.URLField(blank=True)
    is_live = models.BooleanField(default=False)
    is_featured = models.BooleanField(default=False)
    registration_required = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-date", "-time"]

    def __str__(self):
        return f"{self.title} — {self.date}"


class EventRegistration(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name="registrations")
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True)
    num_guests = models.PositiveIntegerField(default=1)
    message = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.name} — {self.event.title}"
