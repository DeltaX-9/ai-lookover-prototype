from OTXv2 import OTXv2
from OTXv2 import IndicatorTypes
otx = OTXv2("d3c92f3928c349e9851d26ee4216c53adac587c6e97f55f4ebee54ff9f8f25f1")



def get_indicator_md5(md5):
    indicator = otx.get_indicator_details_full(IndicatorTypes.FILE_HASH_MD5, md5)
    return indicator


def get_indicator_ip(ip):
    indicator = otx.get_indicator_details_full(IndicatorTypes.IPv4, ip)
    return indicator


def get_indicator_domain(domain):
    indicator = otx.get_indicator_details_full(IndicatorTypes.DOMAIN, domain)
    return indicator


def get_indicator_url(url):
    indicator = otx.get_indicator_details_full(IndicatorTypes.URL, url)
    return indicator


def get_indicator_email(email):
    indicator = otx.get_indicator_details_full(IndicatorTypes.EMAIL, email)
    return indicator

def get_indicator_sha1(hash):
    indicator = otx.get_indicator_details_full(IndicatorTypes.FILE_HASH_SHA1, hash)
    return indicator

def get_indicator_sha256(hash):
    indicator = otx.get_indicator_details_full(IndicatorTypes.FILE_HASH_SHA256, hash)
    return indicator


def get_ioc_data(ioc_type, ioc):
    if ioc_type == "md5":
        return get_indicator_md5(ioc)
    elif ioc_type == "ip":
        return get_indicator_ip(ioc)
    elif ioc_type == "domain":
        return get_indicator_domain(ioc)
    elif ioc_type == "url":
        return get_indicator_url(ioc)
    elif ioc_type == "email":
        return get_indicator_email(ioc)
    elif ioc_type == "sha1":
        return get_indicator_sha1(ioc)
    elif ioc_type == "sha256":
        return get_indicator_sha256(ioc)
    else:
        return None