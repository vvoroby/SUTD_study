from django.test import TestCase
from django.urls import reverse

from .models import Review


class ReviewPageTests(TestCase):
    def test_only_verified_reviews_are_shown(self):
        Review.objects.create(
            full_name="Проверенный Автор",
            email="verified@example.com",
            text="Этот отзыв должен быть виден",
            is_verified=True,
        )
        Review.objects.create(
            full_name="Непроверенный Автор",
            email="hidden@example.com",
            text="Этот отзыв не должен быть виден",
        )

        response = self.client.get(reverse("review_list"))

        self.assertContains(response, "Проверенный Автор")
        self.assertNotContains(response, "Непроверенный Автор")

    def test_post_creates_unverified_review(self):
        response = self.client.post(
            reverse("review_list"),
            {
                "full_name": "Новый Автор",
                "email": "new@example.com",
                "text": "Новый отзыв",
            },
        )

        self.assertRedirects(response, reverse("review_list"))
        review = Review.objects.get(full_name="Новый Автор")
        self.assertFalse(review.is_verified)

    def test_required_fields_are_validated(self):
        response = self.client.post(reverse("review_list"), {})

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Review.objects.count(), 0)
        self.assertTrue(response.context["form"].errors)
