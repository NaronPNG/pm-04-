from datetime import timedelta

from django.contrib.auth.models import User
from django.test import TestCase
from django.urls import reverse
from django.utils import timezone

from .models import Clients, Priorities, RequestStatuses, Requests, Roles, Services, Users

LIST_URL = 'requests_list'
TEST_PASSWORD = 'StrongPassword123'


class RequestListViewTests(TestCase):
    @classmethod
    def setUpTestData(cls):
        cls.staff_user = User.objects.create_user(
            username='tester',
            password=TEST_PASSWORD,
        )
        moment = timezone.now()
        operator_role = Roles.objects.create(
            name='Operator',
            description='Обработка заявок',
        )
        operator = Users.objects.create(
            username='operator',
            password_hash='hashed-password',
            last_name='Ivanov',
            first_name='Ivan',
            email='operator@example.com',
            role=operator_role,
            is_active=True,
            created_at=moment,
            updated_at=moment,
        )
        customer = Clients.objects.create(
            company_name='Test LLC',
            contact_person='Petr Petrov',
            email='client@example.com',
            phone='+79990000000',
            created_at=moment,
            updated_at=moment,
        )
        support_service = Services.objects.create(
            name='Technical Support',
            description='Client support',
            is_active=True,
            created_at=moment,
        )
        status_open = RequestStatuses.objects.create(name='Open', description='Новая')
        status_closed = RequestStatuses.objects.create(name='Closed', description='Закрыта')
        prio_high = Priorities.objects.create(name='High', level_value=10)
        prio_low = Priorities.objects.create(name='Low', level_value=1)

        for n in range(12):
            Requests.objects.create(
                client=customer,
                service=support_service,
                status=status_open if n < 11 else status_closed,
                priority=prio_high if n < 11 else prio_low,
                created_by_user=operator,
                assigned_to_user=operator,
                title=f'Request {n}',
                description='Request description',
                created_at=moment - timedelta(minutes=n),
                updated_at=moment - timedelta(minutes=n),
            )

        Requests.objects.create(
            client=customer,
            service=support_service,
            status=status_closed,
            priority=prio_low,
            created_by_user=operator,
            assigned_to_user=operator,
            title='Printer setup',
            description='Network printer configuration',
            created_at=moment - timedelta(days=1),
            updated_at=moment - timedelta(days=1),
        )

    def _login(self):
        self.client.login(username='tester', password=TEST_PASSWORD)

    def test_anonymous_redirects_to_login(self):
        resp = self.client.get(reverse(LIST_URL))
        self.assertRedirects(resp, '/login/?next=/requests/')

    def test_authenticated_user_gets_200(self):
        self._login()
        resp = self.client.get(reverse(LIST_URL))
        self.assertEqual(resp.status_code, 200)

    def test_uses_list_template(self):
        self._login()
        resp = self.client.get(reverse(LIST_URL))
        self.assertTemplateUsed(resp, 'requests_list.html')

    def test_page_heading_visible(self):
        self._login()
        resp = self.client.get(reverse(LIST_URL))
        self.assertContains(resp, 'Заявки')

    def test_search_filter(self):
        self._login()
        resp = self.client.get(reverse(LIST_URL), {'search': 'Printer'})
        self.assertContains(resp, 'Printer setup')
        self.assertNotContains(resp, 'Request 0')

    def test_search_min_length_validation(self):
        self._login()
        resp = self.client.get(reverse(LIST_URL), {'search': 'a'})
        self.assertContains(resp, 'Введите не менее 2 символов.')

    def test_status_filter(self):
        self._login()
        closed_id = RequestStatuses.objects.get(name='Closed').pk
        resp = self.client.get(reverse(LIST_URL), {'status': closed_id})
        self.assertContains(resp, 'Printer setup')
        self.assertNotContains(resp, 'Request 0')

    def test_pagination_defaults(self):
        self._login()
        resp = self.client.get(reverse(LIST_URL))
        page = resp.context['page_obj']
        self.assertEqual(page.paginator.per_page, 10)
        self.assertEqual(page.paginator.num_pages, 2)
        self.assertEqual(len(page.object_list), 10)
