from django.http import JsonResponse
from django.shortcuts import render
from django.views.decorators.http import require_safe

from .models import Issue


def select_issues(request):
    choices = {"status": Issue.Status.values, "severity": Issue.Severity.values}
    filters = {}
    for field, allowed in choices.items():
        values = request.GET.getlist(field)
        if len(values) > 1 or (values and values[0] and values[0] not in allowed):
            return filters, f"Invalid {field} filter."
        if values and values[0]:
            filters[field] = values[0]
    return filters, None


@require_safe
def board(request):
    filters, error = select_issues(request)
    context = {
        "statuses": Issue.Status.choices,
        "severities": Issue.Severity.choices,
        "selected": filters,
        "error": error,
        "issues": [] if error else Issue.objects.filter(**filters),
    }
    return render(request, "workboard/board.html", context, status=400 if error else 200)


@require_safe
def issue_list(request):
    filters, error = select_issues(request)
    if error:
        return JsonResponse({"error": error}, status=400)
    items = list(Issue.objects.filter(**filters).values("id", "title", "status", "severity"))
    return JsonResponse({"count": len(items), "issues": items})
