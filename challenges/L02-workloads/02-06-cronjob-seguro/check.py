from k8slab.engine import tr


def check(k):
    r = []
    t = lambda c, m: r.append((bool(c), m))
    c = k.get("c0206", "cronjob", "report")
    t(c, tr("Existe el CronJob `report`", "CronJob `report` exists"))
    if not c: return r
    s = c["spec"]
    t(s["schedule"] == "* * * * *" or s["schedule"] == "*/1 * * * *", tr(f"Cada minuto (actual: {s['schedule']})", f"Every minute (current: {s['schedule']})"))
    t(s.get("concurrencyPolicy") == "Forbid", tr(f"concurrencyPolicy=Forbid (actual: {s.get('concurrencyPolicy')})", f"concurrencyPolicy=Forbid (current: {s.get('concurrencyPolicy')})"))
    t(s.get("successfulJobsHistoryLimit") == 1, "successfulJobsHistoryLimit=1")
    t(s.get("failedJobsHistoryLimit") == 1, "failedJobsHistoryLimit=1")
    return r
