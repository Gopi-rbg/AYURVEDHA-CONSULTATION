from django.test import TestCase
from django.urls import reverse


class HomeViewTests(TestCase):
    def test_get_remedy_for_headache(self):
        """Posting a symptom should return an ayurvedic-style remedy listing and disclaimer."""
        response = self.client.post(reverse('home'), {'symptoms': 'I have a terrible headache'})
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Suggested Remedy')
        self.assertContains(response, 'sesame oil')
        self.assertContains(response, 'not a medical diagnosis')

    def test_no_symptoms_yields_no_remedy(self):
        response = self.client.post(reverse('home'), {'symptoms': ''})
        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, 'alert')


class DoctorViewTests(TestCase):
    def setUp(self):
        from django.contrib.auth.models import User
        self.user = User.objects.create_user(username='doc', password='pass', first_name='Rajesh', last_name='Kumar')
        from .models import Doctor
        self.doctor = Doctor.objects.create(user=self.user, specialization='Ayurveda Orthopedic Specialist', bio='Test bio', experience_years=10, consultation_fee=100, location='Mumbai', rating=4.8)

    def test_doctor_list_and_detail(self):
        # list view should contain doctor's name and specialization
        resp = self.client.get(reverse('doctor_list'))
        self.assertContains(resp, 'Dr. Rajesh Kumar')
        self.assertContains(resp, 'Ayurveda Orthopedic Specialist')

        # detail page loads and shows rating
        resp2 = self.client.get(reverse('doctor_detail', args=[self.doctor.id]))
        self.assertEqual(resp2.status_code, 200)
        self.assertContains(resp2, '4.8')

