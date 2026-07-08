import requests
import xml.etree.ElementTree as ET


class MyAir3:

    def __init__(self, host, password="password"):
        self.host = host
        self.password = password
        self.session = requests.Session()

    def login(self):

        url = f"http://{self.host}/login?password={self.password}"

        r = self.session.get(url, timeout=5)

        root = ET.fromstring(r.text)

        auth = root.find("authenticated")

        return auth is not None and auth.text == "1"

    def get_system(self):

        url = f"http://{self.host}/getSystemData"

        r = self.session.get(url, timeout=5)

        return ET.fromstring(r.text)

    def get_zone(self, zone):

        url = f"http://{self.host}/getZoneData?zone={zone}"

        r = self.session.get(url, timeout=5)

        return ET.fromstring(r.text)
