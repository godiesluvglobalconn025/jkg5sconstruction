from django.test import Client, TestCase
from django.urls import reverse
from django.utils.html import escape
import re
from .models import ContactInquiry, RealEstateOffering, Service


class WebsiteTests(TestCase):
    def test_seeded_services_and_real_estate_exist(self):
        self.assertEqual(Service.objects.count(), 7)
        self.assertTrue(Service.objects.filter(slug='real-estate').exists())
        self.assertEqual(RealEstateOffering.objects.count(), 4)

    def test_home_page_renders_services_and_real_estate(self):
        response = self.client.get(reverse('website:home'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Real Estate Division')
        self.assertContains(response, 'Real Estate Development &amp; Property Services')
        self.assertContains(response, 'Building Construction')
        self.assertContains(response, 'og:image')

    def test_about_page_renders(self):
        response = self.client.get(reverse('website:about'))
        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Our Vision')
        self.assertContains(response, 'Our Mission')
        self.assertContains(response, 'Our Core Values')

    def test_contact_page_renders_service_dropdown_and_preselects(self):
        response = self.client.get(reverse('website:contact') + '?service=real-estate')
        self.assertEqual(response.status_code, 200)
        for svc in Service.objects.all():
            self.assertContains(response, escape(str(svc)))
        real_estate = Service.objects.get(slug='real-estate')
        self.assertEqual(response.context['form'].initial.get('service'), real_estate.pk)

    def test_contact_form_persists_inquiry_and_selected_service_in_db(self):
        svc = Service.objects.get(slug='real-estate')

        response = self.client.post(
            reverse('website:contact'),
            data={
                'full_name': 'Amina Bello',
                'phone': '08051234567',
                'email': 'amina@example.com',
                'project_location': 'Bauchi, Bauchi State',
                'preferred_contact': ContactInquiry.CONTACT_WHATSAPP,
                'service': svc.pk,
                'message': 'Interested in a 4-bedroom duplex estate plot.',
            },
            follow=True,
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(ContactInquiry.objects.count(), 1)
        inquiry = ContactInquiry.objects.first()
        self.assertTrue(inquiry.reference_code.startswith('JKG-'))
        self.assertEqual(list(inquiry.services.values_list('slug', flat=True)), ['real-estate'])
        self.assertContains(response, inquiry.reference_code)

    def test_contact_form_requires_service_selection(self):
        response = self.client.post(
            reverse('website:contact'),
            data={
                'full_name': 'John Doe',
                'phone': '08031234567',
                'email': '',
                'project_location': 'Jos',
                'preferred_contact': ContactInquiry.CONTACT_PHONE,
                'service': '',
                'message': 'Test inquiry without service selected.',
            },
        )
        self.assertEqual(response.status_code, 200)
        self.assertEqual(ContactInquiry.objects.count(), 0)
        self.assertContains(response, 'Please select a service.')

    def test_contact_form_enforced_csrf_and_no_cache_headers(self):
        csrf_client = Client(enforce_csrf_checks=True)
        get_resp = csrf_client.get(reverse('website:contact'))
        self.assertEqual(get_resp.status_code, 200)
        self.assertIn('no-store', get_resp.headers.get('Cache-Control', ''))
        match = re.search(r'name="csrfmiddlewaretoken" value="([^"]+)"', get_resp.content.decode())
        self.assertIsNotNone(match)

        svc = Service.objects.get(slug='building-construction')
        post_resp = csrf_client.post(
            reverse('website:contact'),
            data={
                'csrfmiddlewaretoken': match.group(1),
                'full_name': 'Chinedu Okafor',
                'phone': '08050939972',
                'email': '',
                'project_location': 'Jos',
                'preferred_contact': ContactInquiry.CONTACT_PHONE,
                'service': svc.pk,
                'message': 'CSRF check test.',
            },
            follow=True,
        )
        self.assertEqual(post_resp.status_code, 200)
        self.assertEqual(ContactInquiry.objects.count(), 1)
