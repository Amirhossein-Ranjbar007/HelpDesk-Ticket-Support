
from rest_framework.throttling import SimpleRateThrottle




class ChangePasswordThrottle(SimpleRateThrottle):

    scope = 'change-password'

    def get_cache_key(self, request, view):
        phone = request.user.phone
        indent = self.get_ident(request)

        return f'change-password:{phone}-{indent}'



class ProfileViewThrottle(SimpleRateThrottle):

    scope = 'profile-view'

    def get_cache_key(self, request, view):
        phone = request.user.phone
        indent = self.get_ident(request)

        return f'profile-view:{phone}-{indent}'


class UpdateProfileThrottle(SimpleRateThrottle):

    scope = 'profile-update'

    def get_cache_key(self, request, view):
        return self.get_ident(request)






