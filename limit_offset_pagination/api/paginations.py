from rest_framework.pagination import LimitOffsetPagination

class Mypagination(LimitOffsetPagination) :
    default_limit = 5
    # clent agar limit pass nahi karta h to 5 records ina apge dikhege
    max_limit = 6
    # isse jyada limit client nahi de sakta