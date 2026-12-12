"""Pure execution mathematics; normalized scores and bounded retry."""
def priority(value, urgency, unlock, reuse, effort, risk):
    xs=(value,urgency,unlock,reuse,effort,risk)
    if not all(0 <= x <= 1 for x in xs): raise ValueError("normalized inputs required")
    return (.4*value+.2*urgency+.25*unlock+.15*reuse)/(.1+effort+risk)

def retry_delay(attempt, base=2, cap=60):
    if not isinstance(attempt,int) or attempt<0 or base<=0 or cap<base: raise ValueError("invalid retry parameters")
    return min(cap,base*2**min(attempt,1024))

def ready(predecessors):
    return all(x is True for x in predecessors)
