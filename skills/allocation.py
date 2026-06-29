def allocate(score):
    if score>=80:return {"ambulances":2,"teams":2,"food":100}
    if score>=50:return {"ambulances":1,"teams":1,"food":40}
    return {"ambulances":0,"teams":1,"food":10}
