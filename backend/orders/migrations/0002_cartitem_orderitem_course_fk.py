from django.db import migrations, models
import django.db.models.deletion


class Migration(migrations.Migration):

    dependencies = [
        ("courses", "0002_topic_uniq_topic_course_slug"),
        ("orders", "0001_initial"),
    ]

    operations = [
        migrations.RemoveConstraint(
            model_name="cartitem",
            name="uniq_cart_item_cart_course",
        ),
        migrations.RemoveConstraint(
            model_name="cartitem",
            name="chk_cart_item_course_id_positive",
        ),
        migrations.RemoveConstraint(
            model_name="orderitem",
            name="uniq_order_item_order_course",
        ),
        migrations.RemoveConstraint(
            model_name="orderitem",
            name="chk_order_item_course_id_positive",
        ),
        migrations.RenameField(
            model_name="cartitem",
            old_name="course_id",
            new_name="course",
        ),
        migrations.RenameField(
            model_name="orderitem",
            old_name="course_id",
            new_name="course",
        ),
        migrations.AlterField(
            model_name="cartitem",
            name="course",
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.PROTECT,
                related_name="cart_items",
                to="courses.course",
                verbose_name="khóa học",
            ),
        ),
        migrations.AlterField(
            model_name="orderitem",
            name="course",
            field=models.ForeignKey(
                on_delete=django.db.models.deletion.PROTECT,
                related_name="order_items",
                to="courses.course",
                verbose_name="khóa học",
            ),
        ),
        migrations.AddConstraint(
            model_name="cartitem",
            constraint=models.UniqueConstraint(
                fields=("cart", "course"),
                name="uniq_cart_item_cart_course",
            ),
        ),
        migrations.AddConstraint(
            model_name="orderitem",
            constraint=models.UniqueConstraint(
                fields=("order", "course"),
                name="uniq_order_item_order_course",
            ),
        ),
    ]
