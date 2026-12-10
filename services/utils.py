import secrets
from django.core.cache import cache
from .sms import send_otp_code



def generate_code():
    return str(secrets.randbelow(900000)+(100000))



def send_sms(phone):
    otp = generate_code()

    cache.set(f'otp_{phone}', otp, timeout=120)

    response = send_otp_code(phone, otp)

    if response is None:
        cache.delete(f'otp_{phone}')
        return False

    return True



def verify_otp(phone, otp):

    saved_otp = cache.get(f'otp_{phone}')

    if saved_otp is None:
        return False 

    if saved_otp != otp:
        return False

    cache.delete(f'otp_{phone}')
    return True


