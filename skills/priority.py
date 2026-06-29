def calculate_priority(severity,affected=1):
    base={"low":20,"medium":50,"high":80}.get(severity,10)
    return min(100,base+affected)
