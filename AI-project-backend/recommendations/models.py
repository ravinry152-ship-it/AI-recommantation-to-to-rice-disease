from django.db import models

class RiceDisease(models.Model):
    # code_name ត្រូវតែត្រូវគ្នាទៅនឹងឈ្មោះដែល AI ទាយចេញមក (ឧទាហរណ៍៖ 'brown_spot')
    code_name = models.CharField(max_length=100, unique=True, verbose_name="លេខកូដសម្គាល់ AI")
    name_kh = models.CharField(max_length=200, verbose_name="ឈ្មោះជំងឺ (ភាសាខ្មែរ)")
    description = models.TextField(verbose_name="ការពិពណ៌នាអំពីជំងឺ")
    symptoms = models.TextField(verbose_name="រោគសញ្ញាសម្គាល់")

    def __str__(self):
        return self.name_kh

class TreatmentAdvice(models.Model):
    disease = models.OneToOneField(RiceDisease, on_delete=models.CASCADE, related_name="advice")
    
    # យើងប្រើ TextField ដើម្បីរក្សាទុកជា List (បំបែកដោយការចុះបន្ទាត់ ឬក្បៀស)
    medicine_list = models.TextField(help_text="បញ្ជីឈ្មោះថ្នាំសម្លាប់សត្វល្អិត ឬថ្នាំព្យាបាល")
    fertilizer_plan = models.TextField(help_text="ការណែនាំអំពីការប្រើប្រាស់ជី")
    
    # ព័ត៌មានបន្ថែមសម្រាប់កសិករ
    low_cost_method = models.TextField(verbose_name="វិធីសាស្ត្រចំណាយតិច")
    estimated_budget = models.CharField(max_length=100, verbose_name="ថវិកាប្រហាក់ប្រហែល")

    def __str__(self):
        return f"ដំណោះស្រាយសម្រាប់ {self.disease.name_kh}"


