"""Read-only offline evidence check, not an admission decision."""
import json
import re
from decimal import Decimal
from hashlib import sha256
from pathlib import Path
from pypdf import PdfReader

HERE = Path(__file__).resolve().parent
SNAP = HERE.parents[1] / 'data/snapshots/20261217T124448Z-511010'


def verify():
    meta = json.loads((SNAP / 'manifest.json').read_text(encoding='utf8'))
    pdf = SNAP / 'notice.pdf'
    raw = pdf.read_bytes()
    if (meta['status'] != 200 or len(raw) != meta['size'] or
            sha256(raw).hexdigest() != meta['sha256'] or
            meta['url'] not in (HERE / 'REVIEW.md').read_text(encoding='utf8')):
        raise ValueError('unverified response')
    text = re.sub(r'\s+', '', ''.join(p.extract_text() for p in PdfReader(pdf).pages))
    for field in ('基金主代码511010', '公告送出日期：2026年12月17日', '权益登记日2026年12月21日',
                  '除息日2026年12月22日', '现金红利发放日2026年12月25日', '本基金无红利再投资方式'):
        if text.count(field) != 1:
            raise ValueError(field)
    amount, = re.findall(r'本次分红方案（单位：元/10份基金份额）([0-9.]+)', text)
    if Decimal(amount) / 10 != Decimal('1.1084'):
        raise ValueError('amount per unit')
    print('511010: CNY 1.1084 per unit; notice only, no posting')


if __name__ == '__main__':
    verify()
