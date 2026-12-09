from io import BytesIO

from django.http import HttpResponse
from django.contrib import messages
from django.core.paginator import Paginator
from django.shortcuts import get_object_or_404, redirect, render
from django.urls import reverse
from django.utils.html import escape
from django.utils.text import slugify
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import Paragraph, SimpleDocTemplate

from .models import (
	Education,
	Experience,
	Highlight,
	Contact,
	PortfolioProfile,
	SkillCategory,
	addblog,
)
from .forms import ContactForm


# --------------- MAIN WEB PAGES -----------------------------

def index(request):
	contact_form = ContactForm(request.POST or None)
	if request.method == 'POST' and contact_form.is_valid():
		Contact.objects.create(
			F_name=contact_form.cleaned_data['first_name'],
			L_name=contact_form.cleaned_data['last_name'],
			email=contact_form.cleaned_data['email'],
			phone='',
			content=contact_form.cleaned_data['message'],
		)
		messages.success(request, 'Thanks for reaching out. Your note is on its way.')
		return redirect(f"{reverse('kanhaiya')}#contact")

	profile = PortfolioProfile.objects.first()
	projects = addblog.objects.order_by('-timeStamp')[:4]
	skill_categories = list(SkillCategory.objects.all())
	for category in skill_categories:
		category.skill_list = [skill.strip() for skill in category.skills.split(',') if skill.strip()]
	experiences = list(Experience.objects.all())
	for experience in experiences:
		experience.responsibility_list = [item.strip() for item in experience.responsibilities.splitlines() if item.strip()]
	projects = list(projects)
	for project in projects:
		project.tech_list = [item.strip() for item in project.tech_stack.split(',') if item.strip()]
	return render(request, 'index.html', {
		'profile': profile,
		'highlights': Highlight.objects.all(),
		'skill_categories': skill_categories,
		'experiences': experiences,
		'educations': Education.objects.all(),
		'projects': projects,
		'contact_form': contact_form,
	})


def projects(request):
	project_page = Paginator(addblog.objects.order_by('-timeStamp'), 9).get_page(request.GET.get('page'))
	return render(request, 'projects.html', {'projects': project_page})


def project_detail(request, project_id):
	project = get_object_or_404(addblog, sno=project_id)
	related_projects = addblog.objects.exclude(sno=project_id).order_by('-timeStamp')[:3]
	return render(request, 'project_detail.html', {
		'project': project,
		'related_projects': related_projects,
	})


def download_cv(request):
	profile = PortfolioProfile.objects.first()
	if profile is None:
		return HttpResponse('Add a portfolio profile before generating a CV.', status=404)

	buffer = BytesIO()
	document = SimpleDocTemplate(
		buffer,
		pagesize=letter,
		title=f'{profile.name} CV',
		author=profile.name,
		leftMargin=0.7 * inch,
		rightMargin=0.7 * inch,
		topMargin=0.6 * inch,
		bottomMargin=0.6 * inch,
	)
	styles = getSampleStyleSheet()
	styles.add(ParagraphStyle(
		name='CVName', parent=styles['Title'], fontName='Helvetica-Bold',
		fontSize=22, leading=27, textColor=colors.HexColor('#0f172a'), alignment=TA_LEFT,
		spaceAfter=4,
	))
	styles.add(ParagraphStyle(
		name='CVRole', parent=styles['Normal'], fontSize=11, leading=15,
		textColor=colors.HexColor('#2563eb'), spaceAfter=8,
	))
	styles.add(ParagraphStyle(
		name='CVSection', parent=styles['Heading2'], fontSize=12, leading=15,
		textColor=colors.HexColor('#1d4ed8'), spaceBefore=12, spaceAfter=5,
	))
	styles.add(ParagraphStyle(
		name='CVBody', parent=styles['BodyText'], fontSize=9, leading=13,
		textColor=colors.HexColor('#334155'), spaceAfter=4,
	))
	styles.add(ParagraphStyle(
		name='CVItem', parent=styles['CVBody'], fontSize=9, leading=13,
		leftIndent=12, firstLineIndent=-8, spaceAfter=3,
	))

	story = []
	def add_text(value, style='CVBody', markup=False):
		if value:
			text = (str(value) if markup else escape(str(value)))
			text = text.replace('\r\n', '\n').replace('\n', '<br/>')
			story.append(Paragraph(text, styles[style]))

	def add_section(title):
		story.append(Paragraph(escape(title), styles['CVSection']))

	add_text(profile.name, 'CVName')
	add_text(profile.role, 'CVRole')
	contact = '  |  '.join(value for value in (profile.email, profile.phone, profile.location) if value)
	add_text(contact)
	add_section('Professional Summary')
	add_text(profile.hero_description)
	if profile.about_content:
		add_text(profile.about_content)

	highlights = list(Highlight.objects.all())
	if highlights:
		add_section('Highlights')
		for item in highlights:
			add_text(f'<b>{escape(item.title)}</b> — {escape(item.description)}', 'CVItem', markup=True)

	skill_categories = list(SkillCategory.objects.all())
	if skill_categories:
		add_section('Skills')
		for category in skill_categories:
			add_text(f'<b>{escape(category.title)}:</b> {escape(category.skills)}', markup=True)

	experiences = list(Experience.objects.all())
	if experiences:
		add_section('Professional Experience')
		for item in experiences:
			add_text(f'<b>{escape(item.role)}</b> — {escape(item.company)} | {escape(item.date_range)}', markup=True)
			for responsibility in item.responsibilities.splitlines():
				add_text(f'• {escape(responsibility)}', 'CVItem')

	projects = list(addblog.objects.order_by('-timeStamp')[:8])
	if projects:
		add_section('Selected Projects')
		for project in projects:
			add_text(f'<b>{escape(project.p_name)}</b> — {escape(project.Decri)}', markup=True)
			add_text(project.content)

	educations = list(Education.objects.all())
	if educations:
		add_section('Education')
		for item in educations:
			add_text(f'<b>{escape(item.degree)}</b> — {escape(item.institution)}', 'CVItem', markup=True)

	document.build(story)
	filename = f'{slugify(profile.name) or "portfolio"}-cv.pdf'
	response = HttpResponse(buffer.getvalue(), content_type='application/pdf')
	response['Content-Disposition'] = f'attachment; filename="{filename}"'
	return response

