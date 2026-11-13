"""Read-only public-document download/receipt; no disk writes or credentials.

Optional --render emits a JPEG base64 field for visual inspection of page 26.
Dependencies: pymupdf and Pillow only for --render. Network/source can change.
"""
import argparse
import base64
import hashlib
import http.cookiejar
import io
import json
import urllib.parse
import urllib.request
from html.parser import HTMLParser

URL = 'https://stc.vinhlong.gov.vn/chi-tiet-van-ban/VB_ID%3D17223'
CONTROL = 'dnn$ctr27990$QLVB_CHITIETVANBAN$dgFile$ctl02$btnTaiXuong'


class Inputs(HTMLParser):
    def __init__(self):
        super().__init__()
        self.fields = {}

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'input' and a.get('type') == 'hidden' and a.get('name'):
            self.fields[a['name']] = a.get('value', '')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--render', action='store_true')
    args = ap.parse_args()
    opener = urllib.request.build_opener(urllib.request.HTTPCookieProcessor(http.cookiejar.CookieJar()))
    parser = Inputs()
    parser.feed(opener.open(URL, timeout=25).read().decode('utf-8', 'replace'))
    parser.fields['__EVENTTARGET'] = CONTROL
    parser.fields['__EVENTARGUMENT'] = ''
    request = urllib.request.Request(URL, data=urllib.parse.urlencode(parser.fields).encode(),
                                     headers={'Content-Type': 'application/x-www-form-urlencoded'})
    pdf_bytes = opener.open(request, timeout=25).read()
    if not pdf_bytes.startswith(b'%PDF'):
        raise ValueError('Public download no longer returns a PDF')
    result = {'url': URL, 'control': CONTROL, 'bytes': len(pdf_bytes),
              'sha256': hashlib.sha256(pdf_bytes).hexdigest()}
    if args.render:
        import pymupdf
        from PIL import Image
        doc = pymupdf.open(stream=pdf_bytes, filetype='pdf')
        result['pages'] = len(doc)
        pix = doc[25].get_pixmap(matrix=pymupdf.Matrix(1.4, 1.4))
        im = Image.frombytes('RGB', [pix.width, pix.height], pix.samples)
        buf = io.BytesIO()
        im.save(buf, format='JPEG', quality=88)
        result['jpeg_base64'] = base64.b64encode(buf.getvalue()).decode()
    print(json.dumps(result))


if __name__ == '__main__':
    main()
