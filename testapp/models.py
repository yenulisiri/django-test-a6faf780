from django.db import models
from django.contrib.auth.models import User

class Calculation(models.Model):
    """
    Represents a single calculation performed by the calculator.
    """
    a = models.FloatField(help_text="First number in the calculation.")
    b = models.FloatField(help_text="Second number in the calculation.")
    operation = models.CharField(
        max_length=10,
        choices=[
            ('add', 'Addition'),
            ('subtract', 'Subtraction'),
            ('multiply', 'Multiplication'),
            ('divide', 'Division'),
        ],
        help_text="The type of operation performed."
    )
    result = models.FloatField(help_text="The result of the calculation.")
    timestamp = models.DateTimeField(auto_now_add=True, help_text="Timestamp of when the calculation was performed.")

    def __str__(self):
        return f"{self.a} {self.operation} {self.b} = {self.result}"