from dotenv import load_dotenv
import os
import json
load_dotenv()

from OTXv2 import OTXv2
from OTXv2 import IndicatorTypes
otx = OTXv2(os.getenv("OTX_ALIEN_VAULT_API_KEY"))

def get_ioc_details(ioc_type, ioc_value):
    data = otx.get_indicator_details_full(ioc_type, ioc_value)
    return data