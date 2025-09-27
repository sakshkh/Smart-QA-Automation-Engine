from django.db import models

class TestCase(models.Model):
    title = models.CharField(max_length=255)
    description = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.title

class TestResult(models.Model):
    test_case = models.ForeignKey(TestCase, related_name='results', on_delete=models.CASCADE)
    status = models.CharField(max_length=50)  # e.g., 'Passed', 'Failed'
    executed_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.test_case.title} - {self.status}"