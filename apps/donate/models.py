from django.db import models


class DonationCause(models.Model):
    name = models.CharField(max_length=300)
    description = models.TextField(blank=True)
    goal_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    current_amount = models.DecimalField(max_digits=12, decimal_places=2, default=0)
    image = models.ImageField(upload_to="donate/causes/", blank=True, null=True)
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ["-is_active", "name"]

    def __str__(self):
        return self.name


class Donation(models.Model):
    donor_name = models.CharField(max_length=200)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=20, blank=True)
    amount = models.DecimalField(max_digits=12, decimal_places=2)
    cause = models.ForeignKey(
        DonationCause, on_delete=models.SET_NULL, null=True, blank=True, related_name="donations"
    )
    message = models.TextField(blank=True)
    transaction_id = models.CharField(max_length=200, blank=True)
    is_anonymous = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["-created_at"]

    def __str__(self):
        display_name = "Anonymous" if self.is_anonymous else self.donor_name
        return f"{display_name} — ₹{self.amount}"
