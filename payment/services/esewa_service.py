import hashlib
import hmac
import base64


def generate_signature(key, message):
    key = key.encode('utf-8')
    message = message.encode('utf-8')

    hmac_sha56 = hmac.new(key, message, hashlib.sha256)
    digest = hmac_sha56.digest()

    #Convert the digest to a Base-64 encoded string
    signature = base64.b64encode(digest).decode('utf-8')
    return signature