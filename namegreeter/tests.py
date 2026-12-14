from django.test import Client, TestCase
from django.urls import reverse

from .models import UserName


class IndexViewTests(TestCase):
    """Проверки главной страницы: форма, сохранение, ошибки и безопасность."""

    def test_get_returns_form(self):
        response = self.client.get(reverse('index'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Пожалуйста представьтесь')

    def test_post_saves_name_and_redirects(self):
        response = self.client.post(reverse('index'), {'name': 'Иван'})
        self.assertRedirects(response, reverse('index'))
        self.assertTrue(UserName.objects.filter(name='Иван').exists())

    def test_greeting_after_save(self):
        UserName.objects.create(name='Мария')
        response = self.client.get(reverse('index'))
        self.assertContains(response, 'Здравствуйте, Мария!')

    def test_empty_name_rejected(self):
        response = self.client.post(reverse('index'), {'name': ''})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(UserName.objects.count(), 0)
        self.assertContains(response, 'Обязательное поле')

    def test_whitespace_name_rejected(self):
        response = self.client.post(reverse('index'), {'name': '   '})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(UserName.objects.count(), 0)

    def test_name_max_length(self):
        self.client.post(reverse('index'), {'name': 'Я' * 100})
        self.assertEqual(UserName.objects.count(), 1)
        self.client.post(reverse('index'), {'name': 'Я' * 101})
        self.assertEqual(UserName.objects.count(), 1)

    def test_html_is_escaped(self):
        UserName.objects.create(name='<script>alert(1)</script>')
        response = self.client.get(reverse('index'))
        self.assertNotContains(response, '<script>alert(1)</script>')
        self.assertContains(response, '&lt;script&gt;')

    def test_csrf_required(self):
        client = Client(enforce_csrf_checks=True)
        response = client.post(reverse('index'), {'name': 'Иван'})
        self.assertEqual(response.status_code, 403)
        self.assertEqual(UserName.objects.count(), 0)

    def test_sql_injection_saved_literally(self):
        payload = "' OR 1=1 --"
        self.client.post(reverse('index'), {'name': payload})
        self.assertEqual(UserName.objects.get().name, payload)

    def test_admin_requires_login(self):
        response = self.client.get('/admin/')
        self.assertEqual(response.status_code, 302)
        self.assertIn('/admin/login/', response.url)

    def test_latest_name_is_shown(self):
        UserName.objects.create(name='Первый')
        UserName.objects.create(name='Второй')
        response = self.client.get(reverse('index'))
        self.assertContains(response, 'Здравствуйте, Второй!')
        self.assertNotContains(response, 'Здравствуйте, Первый!')

    def test_value_retained_on_error(self):
        long_name = 'Я' * 101
        response = self.client.post(reverse('index'), {'name': long_name})
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.context['form']['name'].value(), long_name)
