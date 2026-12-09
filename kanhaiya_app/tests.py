# -*- coding: utf-8 -*-
from __future__ import unicode_literals

from django.core.exceptions import ValidationError
from django.core.files.uploadedfile import SimpleUploadedFile
from django.test import Client, TestCase
from django.urls import reverse

from .models import Contact, Experience, Highlight, PortfolioProfile, addblog
from .validators import validate_pdf_upload


class DynamicCVTests(TestCase):
    def test_homepage_links_to_uploaded_cv(self):
        PortfolioProfile.objects.create(
            hero_description='QA engineer profile.',
            about_description='About summary.',
            about_content='About details.',
            skills_description='Skills overview.',
            experience_description='Experience overview.',
            projects_description='Project overview.',
            contact_description='Contact details.',
            cv_file='resumes/current-cv.pdf',
        )

        response = self.client.get(reverse('kanhaiya'))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'href="/cv/download/"')
        self.assertContains(response, 'href="/media/resumes/current-cv.pdf" download')

    def test_download_generates_pdf_from_profile(self):
        PortfolioProfile.objects.create(
            hero_description='QA engineer profile.',
            about_description='About summary.',
            about_content='About details.',
            skills_description='Skills overview.',
            experience_description='Experience overview.',
            projects_description='Project overview.',
            contact_description='Contact details.',
        )
        Highlight.objects.create(title='Quality focus', description='Reliable test coverage.')
        Experience.objects.create(
            role='QA Engineer',
            company='Example Co.',
            date_range='2024 – Present',
            responsibilities='Built a reliable regression suite.',
        )

        response = self.client.get(reverse('download_cv'))

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response['Content-Type'], 'application/pdf')
        self.assertTrue(response.content.startswith(b'%PDF'))


class PortfolioFlowTests(TestCase):
    def create_project(self, name='Portfolio project'):
        return addblog.objects.create(
            p_name=name,
            author='Kanhaiya',
            content='Project details for visitors.',
            Decri='A project description.',
            p_url='https://example.com/project',
            Img='add_images/project.jpg',
        )

    def test_project_detail_page_renders_project_and_related_work(self):
        project = self.create_project()
        self.create_project(name='Related project')

        response = self.client.get(reverse('project_detail', args=[project.sno]))

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Portfolio project')
        self.assertContains(response, 'Project details for visitors.')
        self.assertContains(response, 'Related project')

    def test_project_detail_does_not_emit_unsafe_legacy_project_urls(self):
        project = self.create_project()
        project.p_url = 'javascript:alert(1)'
        project.save(update_fields=['p_url'])

        response = self.client.get(reverse('project_detail', args=[project.sno]))

        self.assertEqual(response.status_code, 200)
        self.assertNotContains(response, 'javascript:alert(1)')

    def test_project_listing_paginates_and_handles_invalid_page_numbers(self):
        for number in range(10):
            self.create_project(name=f'Project {number}')

        first_page = self.client.get(reverse('projects'))
        second_page = self.client.get(reverse('projects'), {'page': '2'})
        invalid_page = self.client.get(reverse('projects'), {'page': 'invalid'})

        self.assertEqual(first_page.status_code, 200)
        self.assertContains(first_page, 'Page 1 of 2')
        self.assertEqual(len(first_page.context['projects']), 9)
        self.assertEqual(len(second_page.context['projects']), 1)
        self.assertEqual(invalid_page.status_code, 200)
        self.assertEqual(invalid_page.context['projects'].number, 1)

    def test_contact_form_rejects_invalid_email_without_saving(self):
        response = self.client.post(reverse('kanhaiya'), {
            'first_name': 'Visitor',
            'last_name': '',
            'email': 'not-an-email',
            'message': 'Please contact me.',
        })

        self.assertEqual(response.status_code, 200)
        self.assertContains(response, 'Enter a valid email address.')
        self.assertEqual(Contact.objects.count(), 0)

    def test_contact_post_requires_csrf_token(self):
        csrf_client = Client(enforce_csrf_checks=True)

        response = csrf_client.post(reverse('kanhaiya'), {
            'first_name': 'Visitor',
            'email': 'visitor@example.com',
            'message': 'Please contact me.',
        })

        self.assertEqual(response.status_code, 403)
        self.assertEqual(Contact.objects.count(), 0)

    def test_contact_form_saves_valid_message_and_redirects_back(self):
        response = self.client.post(reverse('kanhaiya'), {
            'first_name': 'Visitor',
            'last_name': 'Example',
            'email': 'visitor@example.com',
            'message': 'Please contact me.',
        }, follow=True)

        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.redirect_chain[-1][0], '/#contact')
        self.assertContains(response, 'Thanks for reaching out.')
        contact = Contact.objects.get()
        self.assertEqual(contact.F_name, 'Visitor')
        self.assertEqual(contact.L_name, 'Example')
        self.assertEqual(contact.email, 'visitor@example.com')


class UploadValidationTests(TestCase):
    def test_pdf_upload_requires_a_pdf_signature(self):
        valid_pdf = SimpleUploadedFile('resume.pdf', b'%PDF-1.7\ncontent')
        invalid_pdf = SimpleUploadedFile('resume.pdf', b'not a PDF')

        validate_pdf_upload(valid_pdf)
        with self.assertRaises(ValidationError):
            validate_pdf_upload(invalid_pdf)
