from rest_framework.pagination import PageNumberPagination,LimitOffsetPagination

class CustomPagination(PageNumberPagination):
    page_size = "2"
    page_size_query_param = 'size'
    page_query_param = "PageNumber"


class LimitOffsetClass(LimitOffsetPagination):
    default_limit = 2
    max_limit = 5
    limit_query_param = "LIMIT"
    offset_query_param = "OFFSET"