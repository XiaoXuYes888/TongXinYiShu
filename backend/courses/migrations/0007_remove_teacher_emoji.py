from django.db import migrations


class Migration(migrations.Migration):

    dependencies = [
        ('courses', '0006_teacher_show_on_home'),
    ]

    operations = [
        migrations.RemoveField(
            model_name='teacher',
            name='emoji',
        ),
    ]