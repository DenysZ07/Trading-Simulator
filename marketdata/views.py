from django.shortcuts import get_object_or_404, render
from django.http import JsonResponse
from django.views.decorators.csrf import ensure_csrf_cookie
from .models import Candle, Instrument
from .providers.shapes import Interval




def candles(request, symbol):
    instrument = get_object_or_404(Instrument, symbol=symbol.upper())

    rows = Candle.objects.filter(instrument=instrument, interval=Interval.DAY.value).order_by("timestamp")

    data = [
        {
            "time": row.timestamp,
            "open": float(row.open),
            "high": float(row.high),
            "low": float(row.low),
            "close": float(row.close)
        }
        for row in rows
    ]

    return JsonResponse(data, safe=False)


@ensure_csrf_cookie
def demo(request):
    instruments = Instrument.objects.all().order_by("symbol")
    return render(request, "marketdata/demo.html", {"instruments": instruments})