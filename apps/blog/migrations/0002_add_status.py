from django.db import migrations, models


def set_status(apps, schema_editor):
    BlogPost = apps.get_model('blog', 'BlogPost')
    BlogPost.objects.filter(is_published=True).update(status='published')
    BlogPost.objects.filter(is_published=False).update(status='draft')


def revert_status(apps, schema_editor):
    BlogPost = apps.get_model('blog', 'BlogPost')
    BlogPost.objects.filter(status='published').update(is_published=True)
    BlogPost.objects.exclude(status='published').update(is_published=False)


class Migration(migrations.Migration):

    dependencies = [
        ('blog', '0001_initial'),
    ]

    operations = [
        migrations.AddField(
            model_name='blogpost',
            name='status',
            field=models.CharField(
                max_length=10,
                choices=[('draft', 'Draft'), ('pending', 'Pending review'), ('published', 'Published')],
                default='draft',
            ),
        ),
        migrations.RunPython(set_status, revert_status),
        migrations.RemoveField(
            model_name='blogpost',
            name='is_published',
        ),
    ]
