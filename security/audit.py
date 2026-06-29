from datetime import datetime
def log(action,user="system"):
    return {"action":action,"user":user,"time":datetime.utcnow().isoformat()}
