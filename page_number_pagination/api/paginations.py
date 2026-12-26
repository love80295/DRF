from rest_framework.pagination import PageNumberPagination

class Mypagination(PageNumberPagination) : 
    # this is the subclass use to edit or override the attributes of pagenumberpagination
    page_size = 5
    page_query_param = 'p'
    # is attribute ka matlab , jo 'page' hum query me likjte the waha hum ab 'p' likhege
    # query me p ka matlab page number h 
    # attribute me page_size batata h kitne records dikhane h 
    page_size_query_param = 'records'
    # is sttribute ka use karke client set kar sakta h ki use kitne records chahiye per page
    max_page_size = 10
    # is attribute se client isse jyada record access nahi kar payega , 
    # ye hamne max limi t set kardi h 