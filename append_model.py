import os

model_code = '''
class SpinHistory(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='spin_history')
    prize_name = models.CharField(max_length=200, verbose_name="Tên phần thưởng")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="Ngày quay")

    def __str__(self):
        return f"{self.user.username} - {self.prize_name}"
'''

with open(r'c:\Users\Hieu\Downloads\WEB b2\shop\models.py', 'a', encoding='utf-8') as f:
    f.write(model_code)
