from django.db import models

# Create your models here:

class Department(models.Model):
    dep_name = models.CharField(max_length=100)
    dep_description = models.TextField()

    def __str__(self):
        return self.dep_name

class Doctors(models.Model):
    doc_name = models.CharField(max_length=300)
    doc_spec = models.CharField(max_length=300)
    dept_name = models.ForeignKey(Department, on_delete=models.CASCADE)
    doc_img = models.ImageField(upload_to='doctors')

    def __str__(self):
        return 'Dr.' + self.doc_name + '- (' + self.doc_spec + ')'

class Booking(models.Model):
    pat_name = models.CharField(max_length=300)
    pat_phone = models.CharField(max_length=10)
    pat_email = models.EmailField()
    doc_name = models.ForeignKey(Doctors, on_delete=models.CASCADE)
    book_date = models.DateField()
    booked_on = models.DateField(auto_now=True)


class ContactMessage(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    subject = models.CharField(max_length=250)
    message = models.TextField()
    sent_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"message from {self.name} about '{self.subject}"
    