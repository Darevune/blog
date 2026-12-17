"""Read-only comparison of versioned research candles and the forward display."""
import json, sys
from datetime import date
from urllib.request import urlopen


def candles(view, symbol, cutoff=None):
    result = {}
    for day, *ohlc in view['candles'][symbol]:
        if len(ohlc)!=4 or day in result or date.fromisoformat(day).isoformat()!=day:
            raise ValueError('Invalid or duplicate candle')
        result[day] = ohlc
    if list(result)!=sorted(result) or (cutoff and max(result)!=cutoff):
        raise ValueError('Invalid order or cutoff')
    return result


def compare(live, old, new):
    for view, cutoff in [(old,'2026-12-10'),(new,'2026-12-11')]:
        if view['researchDataVersion']!='verified-'+cutoff:
            raise ValueError('Unexpected profile')
    for code in ('510300','511010','513500','159920'):
        a = candles(live,code)
        b = candles(old,code,'2026-12-10')
        c = candles(new,code,'2026-12-11')
        if set(c)!=set(b)|{'2026-12-11'}:
            raise ValueError('Changed version coverage')
        for other in (a,b):
            overlap = other.keys() & c.keys()
            if not overlap or any(other[t]!=c[t] for t in overlap):
                raise ValueError('No common evidence or changed OHLC: '+code)
        print(code, max(a), len(a.keys() & c.keys()), len(b), len(c))


if __name__=='__main__':
    def read(path):
        with urlopen(sys.argv[1].rstrip('/')+path,timeout=20) as response:
            return json.load(response)
    compare(*(read(p) for p in ('/market-data.json','/api/v8/market-data','/api/v9/market-data')))
