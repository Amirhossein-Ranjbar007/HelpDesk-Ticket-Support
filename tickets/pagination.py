from rest_framework.pagination import PageNumberPagination



class ListTicketPagination(PageNumberPagination):

    page_size = 7
    max_page_size = 10
    page_query_param = 'page'
    page_size_query_param = 'page-size'
    last_page_strings = ('last',)




