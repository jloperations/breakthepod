def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    c = k.get("c0206", "cronjob", "report")
    t(c, "Existe el CronJob `report`")
    if not c: return r
    s = c["spec"]
    t(s["schedule"] == "* * * * *" or s["schedule"] == "*/1 * * * *", f"Cada minuto (actual: {s['schedule']})")
    t(s.get("concurrencyPolicy") == "Forbid", f"concurrencyPolicy=Forbid (actual: {s.get('concurrencyPolicy')})")
    t(s.get("successfulJobsHistoryLimit") == 1, "successfulJobsHistoryLimit=1")
    t(s.get("failedJobsHistoryLimit") == 1, "failedJobsHistoryLimit=1")
    return r
