SHELTERS=[{"name":"A","capacity":120},{"name":"B","capacity":60}]
def best():
    return max(SHELTERS,key=lambda s:s["capacity"])
