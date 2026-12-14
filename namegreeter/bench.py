import statistics
import time

from django.test import Client, TransactionTestCase
from django.urls import reverse

from .models import UserName


def measure_get(client, n):
    t = time.perf_counter()
    for _ in range(n):
        client.get(reverse('index'))
    return (time.perf_counter() - t) / n * 1000


def measure_post(client, n):
    total = 0.0
    for i in range(n):
        t = time.perf_counter()
        client.post(reverse('index'), {'name': f'U{i}'})
        total += time.perf_counter() - t
        client.get(reverse('index'))  # гасим сообщение «Имя сохранено»
    return total / n * 1000


class BenchTests(TransactionTestCase):
    def test_bench(self):
        c = self.client
        for _ in range(20):
            c.get(reverse('index'))

        gets = [measure_get(c, 200) for _ in range(7)]
        print('GET:', [round(v, 2) for v in gets],
              '| медиана:', round(statistics.median(gets), 2))

        posts = [measure_post(c, 100) for _ in range(7)]
        print('POST:', [round(v, 2) for v in posts],
              '| медиана:', round(statistics.median(posts), 2))

        UserName.objects.bulk_create([UserName(name=f'B{i}') for i in range(10000)])
        g10 = [measure_get(c, 100) for _ in range(5)]
        print('GET при 10 000:', [round(v, 2) for v in g10],
              '| медиана:', round(statistics.median(g10), 2))

        p10 = [measure_post(c, 200) for _ in range(3)]
        print('POST при 10 000:', [round(v, 2) for v in p10],
              '| медиана:', round(statistics.median(p10), 2))

        UserName.objects.all().delete()
        clean = Client()
        empty = clean.get(reverse('index'))
        UserName.objects.create(name='Иван')
        named = clean.get(reverse('index'))
        print('HTML без записей:', len(empty.content),
              '| с «Иван»:', len(named.content), 'байт')