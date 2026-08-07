from rest_framework.pagination import PageNumberPagination
from rest_framework.response import Response


class PostPageNumberPagination(PageNumberPagination):
    page_size = 6
    page_query_param = 'page'
    page_size_query_param = 'page_size' #Если хотитет поменять максимальный вывод не 6 а 35
    max_page_size = 30

    def get_paginated_response(self, data):
        return Response({

            'results': data,
            'meta': {
                'count': self.page.paginator.count,
                'total_pages': self.page.paginator.num_pages,
                'current_page': self.page.number,
                'page_size': self.get_page_size(self.request),
                'next': self.get_next_link(),
                'previous': self.get_previous_link(),
            }

        })