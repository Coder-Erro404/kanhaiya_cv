from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('kanhaiya_app', '0006_portfolioprofile_cv_file'),
    ]

    operations = [
        migrations.AddField(
            model_name='addblog',
            name='github_url',
            field=models.URLField(blank=True),
        ),
        migrations.AddField(
            model_name='addblog',
            name='demo_url',
            field=models.URLField(blank=True),
        ),
        migrations.AddField(
            model_name='addblog',
            name='tech_stack',
            field=models.CharField(blank=True, max_length=500),
        ),
        migrations.AddField(
            model_name='experience',
            name='impact',
            field=models.CharField(blank=True, max_length=255),
        ),
        migrations.AddField(
            model_name='experience',
            name='technologies',
            field=models.CharField(blank=True, max_length=500),
        ),
        migrations.AddField(
            model_name='portfolioprofile',
            name='profile_image',
            field=models.ImageField(blank=True, upload_to='profiles/'),
        ),
        migrations.AddField(
            model_name='portfolioprofile',
            name='linkedin_url',
            field=models.URLField(blank=True),
        ),
        migrations.AddField(
            model_name='portfolioprofile',
            name='github_url',
            field=models.URLField(blank=True),
        ),
    ]
