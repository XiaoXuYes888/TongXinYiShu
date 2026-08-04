from django.db import migrations, models


class Migration(migrations.Migration):

    dependencies = [
        ('courses', '0007_remove_teacher_emoji'),
    ]

    operations = [
        migrations.AddField(
            model_name='course',
            name='hot_threshold',
            field=models.PositiveIntegerField(default=15, help_text='已确认报名人数超过此值时显示「火热报名中」，可在后台自定义', verbose_name='火热报名阈值'),
        ),
        migrations.AlterField(
            model_name='course',
            name='max_students',
            field=models.PositiveIntegerField(default=30, verbose_name='最大人数'),
        ),
    ]