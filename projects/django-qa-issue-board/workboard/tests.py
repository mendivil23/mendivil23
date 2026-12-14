from django.test import TestCase
from django.urls import reverse
from .models import Issue


class IssueBoardTests(TestCase):
    fixtures = ["demo_issues"]

    def test_board_shows_all_fixture_records(self):
        response = self.client.get(reverse("board"))
        self.assertContains(response, "Issue list (4)")
        self.assertContains(response, "CSV totals omit the last row")

    def test_board_keeps_selected_status(self):
        response = self.client.get(reverse("board"), {"status": "in_review"})
        self.assertContains(response, 'value="in_review" selected')
        self.assertNotContains(response, "Duplicate notification on refresh")

    def test_api_combines_status_and_severity(self):
        response = self.client.get(reverse("issue_list"), {"status": "open", "severity": "high"})
        self.assertEqual(response.status_code, 200)
        payload = response.json()
        self.assertEqual(payload["count"], 1)
        self.assertEqual([issue["id"] for issue in payload["issues"]], [1])

    def test_valid_filters_with_no_matches(self):
        filters = {"status": "resolved", "severity": "low"}
        self.assertContains(self.client.get(reverse("board"), filters), "No issues match these filters.")
        self.assertEqual(self.client.get(reverse("issue_list"), filters).json(), {"count": 0, "issues": []})

    def test_invalid_status_returns_400(self):
        response = self.client.get(reverse("issue_list"), {"status": "unknown"})
        self.assertEqual(response.status_code, 400)
        self.assertEqual(response.json(), {"error": "Invalid status filter."})

    def test_invalid_severity_shows_readable_error(self):
        response = self.client.get(reverse("board"), {"severity": "urgent"})
        self.assertContains(response, "Invalid severity filter.", status_code=400)

    def test_conflicting_repeated_filters_are_rejected(self):
        response = self.client.get(reverse("issue_list") + "?status=open&status=resolved")
        self.assertEqual(response.status_code, 400)

    def test_empty_filter_selects_all_records(self):
        response = self.client.get(reverse("issue_list"), {"severity": ""})
        self.assertEqual([item["id"] for item in response.json()["issues"]], [1, 2, 3, 4])

    def test_write_method_is_not_supported(self):
        response = self.client.post(reverse("issue_list"), {"title": "Unexpected write"})
        self.assertEqual(response.status_code, 405)
        self.assertEqual(Issue.objects.count(), 4)
