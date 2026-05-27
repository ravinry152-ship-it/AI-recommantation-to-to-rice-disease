from django.db import models
class RiceDisease(models.Model):
    # code_name ត្រូវតែត្រូវគ្នាទៅនឹងឈ្មោះដែល AI ទាយចេញមក (ឧទាហរណ៍៖ 'brown_spot')
    code_name = models.CharField(max_length=100, unique=True, verbose_name="លេខកូដសម្គាល់ AI")
    name_kh = models.CharField(max_length=200, verbose_name="ឈ្មោះជំងឺ (ភាសាខ្មែរ)")
    description = models.TextField(verbose_name="ការពិពណ៌នាអំពីជំងឺ")
    symptoms = models.TextField(verbose_name="រោគសញ្ញាសម្គាល់")

class AnalysisHistory(models.Model):
    image = models.ImageField(upload_to='rice_uploads/%Y/%m/%d/')
    detected_disease = models.ForeignKey(
        RiceDisease,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    confidence_score = models.FloatField(default=0.0) 
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"វិភាគនៅថ្ងៃ {self.created_at}"

