# When the sun sets (NOAA's solar equations, accurate to about a minute; the same as sun.py of the Discord bot, whose daily
# reading goes by the sun in Jerusalem too). tools/changes.py brings its articles out at that time on a Saturday. No extra packages.
import datetime as dt
import math

JERUSALEM = (31.7683, 35.2137)      # latitude and longitude


def sunset(date, place=JERUSALEM):
    """The time of sunset on this date at this place, as a UTC datetime."""
    lat, lon = place
    t = 18.0 - lon / 15             # first guess, hours UTC
    for _ in range(3):
        n = (date.toordinal() + 1721424.5 + t / 24 - 2451545.0) / 36525     # Julian centuries
        L = math.radians((280.46646 + n * (36000.76983 + 0.0003032 * n)) % 360)
        M = math.radians(357.52911 + n * (35999.05029 - 0.0001537 * n))
        e = 0.016708634 - n * (0.000042037 + 0.0000001267 * n)
        node = math.radians(125.04 - 1934.136 * n)
        C = (math.sin(M) * (1.914602 - n * (0.004817 + 0.000014 * n)) + math.sin(2 * M) * (0.019993 - 0.000101 * n)
             + math.sin(3 * M) * 0.000289)
        lam = math.radians(math.degrees(L) + C - 0.00569 - 0.00478 * math.sin(node))
        eps = math.radians(23 + (26 + (21.448 - n * (46.815 + n * (0.00059 - n * 0.001813))) / 60) / 60 + 0.00256 * math.cos(node))
        decl = math.asin(math.sin(eps) * math.sin(lam))
        y = math.tan(eps / 2) ** 2
        eqt = 4 * math.degrees(y * math.sin(2 * L) - 2 * e * math.sin(M) + 4 * e * y * math.sin(M) * math.cos(2 * L)
                               - 0.5 * y * y * math.sin(4 * L) - 1.25 * e * e * math.sin(2 * M))
        ha = math.degrees(math.acos(math.cos(math.radians(90.833)) / (math.cos(math.radians(lat)) * math.cos(decl))
                                    - math.tan(math.radians(lat)) * math.tan(decl)))
        t = (720 - 4 * (lon - ha) - eqt) / 60
    return dt.datetime.combine(date, dt.time(), dt.timezone.utc) + dt.timedelta(hours=t)


def next_sunset(now, weekday, place=JERUSALEM):
    """The first sunset after `now` that falls on this day of the week (0 Monday ... 6 Sunday)."""
    for i in range(8):
        d = now.date() + dt.timedelta(days=i)
        if d.weekday() == weekday and sunset(d, place) > now: return sunset(d, place)
