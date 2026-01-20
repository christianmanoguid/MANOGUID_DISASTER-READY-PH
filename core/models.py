from django.db import models
from django.contrib.auth.models import User

# 1. DisasterType first
class DisasterType(models.Model):
    name = models.CharField(max_length=255)
    description = models.TextField()
    created_by = models.ForeignKey(User, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='disasters/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)# <-- proper closing parenthesis

    def __str__(self):
        return self.name

class Guide(models.Model):
    title = models.CharField(max_length=255)
    content = models.TextField()
    disaster = models.ForeignKey(DisasterType, on_delete=models.CASCADE)
    image = models.ImageField(upload_to='guides/', blank=True, null=True)  # NEW
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title

# 3. CommunityPost next
class CommunityPost(models.Model):
    guide = models.ForeignKey(Guide, on_delete=models.CASCADE, related_name='posts')
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    content = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    approved_by_admin = models.BooleanField(default=True)  # optional, add if you need moderation

    def __str__(self):
        return f"{self.user.username} - {self.guide.title}"

# 4. EmergencyHotline
class EmergencyHotline(models.Model):
    name = models.CharField(max_length=150)
    phone_number = models.CharField(max_length=20)
    description = models.TextField(blank=True)
    created_by = models.ForeignKey(User, on_delete=models.SET_NULL, null=True, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.phone_number}"


# 5. Checklist

class Checklist(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    item = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.item
