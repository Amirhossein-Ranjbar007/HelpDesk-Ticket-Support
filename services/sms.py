from kavenegar import *


def send_otp_code(phone, code):
    try:
        api = KavenegarAPI('')
        params = {'sender':20006660110, 'receptor': phone, 'message': f"your verification code:{code}"}

        response = api.sms_send(params)

    except APIException as e:
        raise ValueError(e)
    except HTTPException as e:
        raise ValueError(e)

    return response