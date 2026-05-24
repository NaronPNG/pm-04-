from django.contrib.auth.decorators import login_required
from django.core.paginator import Paginator
from django.db.models import Q, QuerySet
from django.http import HttpRequest, HttpResponse
from django.shortcuts import render

from .forms import RequestListFilterForm
from .models import Requests

ITEMS_PER_PAGE = 10
RELATED_LOOKUPS = ('client', 'priority', 'service', 'status')


def _fetch_requests() -> QuerySet:
    return (
        Requests.objects.select_related(*RELATED_LOOKUPS)
        .order_by('-created_at', '-id')
    )


def _filter_requests(queryset: QuerySet, form: RequestListFilterForm) -> QuerySet:
    if not form.is_valid():
        return queryset

    data = form.cleaned_data
    term = data.get('search')
    status = data.get('status')
    priority = data.get('priority')

    if term:
        queryset = queryset.filter(
            Q(title__icontains=term)
            | Q(description__icontains=term)
            | Q(client__company_name__icontains=term)
        )
    if status:
        queryset = queryset.filter(status=status)
    if priority:
        queryset = queryset.filter(priority=priority)
    return queryset


def _pagination_query_string(request: HttpRequest) -> str:
    params = request.GET.copy()
    params.pop('page', None)
    return params.urlencode()


@login_required
def requests_list(request: HttpRequest) -> HttpResponse:
    form = RequestListFilterForm(request.GET or None)
    queryset = _filter_requests(_fetch_requests(), form)

    page = Paginator(queryset, ITEMS_PER_PAGE).get_page(request.GET.get('page'))

    return render(
        request,
        'requests_list.html',
        {
            'filter_form': form,
            'page_obj': page,
            'query_string': _pagination_query_string(request),
        },
    )
