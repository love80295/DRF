from rest_framework.throttling import UserRateThrottle

class OverRideThrottle(UserRateThrottle) :
    scope = 'new_throttle' # this is just a name 
    # and define its rate differently in settings