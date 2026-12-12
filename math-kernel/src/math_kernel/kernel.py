"""Bounded, typed mathematical operations. No arbitrary expression evaluation."""
import math
import numpy as np
import networkx as nx
import sympy as sp
from scipy.optimize import linprog
from scipy.integrate import solve_ivp
from z3 import Int, Solver, sat, unsat

def vector(x, limit=1000):
    a = np.asarray(x, dtype=float)
    if a.ndim != 1 or not 0 < a.size <= limit or not np.isfinite(a).all():
        raise ValueError("Expected bounded finite vector")
    return a

def polynomial_roots(coefficients):
    a = vector(coefficients, 9)
    if len(a)<2 or a[0]==0 or max(abs(a))>1e9:
        raise ValueError("Nonzero leading coefficient and degree 1–8 required")
    x = sp.Symbol("x")
    p = sp.Poly.from_list([sp.Rational(str(v)) for v in a], x)
    return {"roots": [str(r) for r in p.all_roots()], "polynomial": str(p.as_expr())}

def cosine(a,b):
    a,b=vector(a),vector(b)
    if a.shape!=b.shape: raise ValueError("Shape mismatch")
    amax,bmax=max(abs(a)),max(abs(b))
    if not amax or not bmax: raise ValueError("Zero vector")
    a,b=a/amax,b/bmax
    return {"similarity":float(np.clip(np.dot(a,b)/(np.linalg.norm(a)*np.linalg.norm(b)),-1,1))}

def graph_path(edges,source,target):
    if len(edges)>5000: raise ValueError("Edge limit")
    g=nx.DiGraph()
    for a,b,w in edges:
        if not isinstance(a,str) or not isinstance(b,str) or not math.isfinite(w) or w<0: raise ValueError("Invalid edge")
        g.add_edge(a,b,weight=min(w,g[a][b]["weight"]) if g.has_edge(a,b) else w)
    return {"path":nx.shortest_path(g,source,target,weight="weight"),"cost":nx.shortest_path_length(g,source,target,weight="weight")}

def bayes(prior,likelihood,false_positive):
    if not all(math.isfinite(x) and 0<=x<=1 for x in (prior,likelihood,false_positive)): raise ValueError("Probability outside [0,1]")
    p=prior*likelihood+(1-prior)*false_positive
    if p==0: raise ValueError("Zero evidence probability")
    return {"posterior":prior*likelihood/p}

def entropy(probabilities):
    p=vector(probabilities)
    if min(p)<0 or not math.isclose(float(sum(p)),1,abs_tol=1e-9): raise ValueError("Invalid distribution")
    return {"bits":float(-sum(x*math.log2(x) for x in p if x>0))}

def optimize(c,A,b):
    c,b=vector(c,100),vector(b,100)
    A=np.asarray(A,dtype=float)
    if A.shape!=(len(b),len(c)) or not np.isfinite(A).all(): raise ValueError("Invalid constraint matrix")
    r=linprog(c,A_ub=A,b_ub=b,bounds=(0,None),method="highs",options={"time_limit":5})
    return {"success":bool(r.success),"status":int(r.status),"solution":r.x.tolist() if r.success else None,"objective":float(r.fun) if r.success else None}

def verify_integer_bounds(lower,upper,minimum_sum):
    if not all(type(x) is int and abs(x)<=10**9 for x in (lower,upper,minimum_sum)): raise ValueError("Bounded integers required")
    x,y=Int("x"),Int("y")
    s=Solver();s.set(timeout=2000);s.add(x>=lower,x<=upper,y>=lower,y<=upper,x+y>=minimum_sum)
    r=s.check()
    return {"status":str(r),"witness":[s.model().eval(v).as_long() for v in (x,y)] if r==sat else None}

def lorenz(initial,duration=1.0):
    x=vector(initial,3)
    if len(x)!=3 or max(abs(x))>100 or not 0<duration<=10: raise ValueError("Invalid simulation bounds")
    def rhs(t,v):
        a,b,c=v
        return [10*(b-a),a*(28-c)-b,a*b-8*c/3]
    r=solve_ivp(rhs,(0,duration),x,t_eval=np.linspace(0,duration,101),rtol=1e-7,atol=1e-9)
    return {"success":bool(r.success),"time":r.t.tolist(),"states":r.y.T.tolist()}

def leaky_neuron(current,steps=100,dt=0.1,tau=10.0):
    if type(steps) is not int or not 1<=steps<=10000 or not all(math.isfinite(v) for v in (current,dt,tau)) or not 0<dt<=tau or abs(current)>100: raise ValueError("Invalid neuron parameters")
    v=0.; spikes=[]
    for i in range(steps):
        v+=dt/tau*(current-v)
        if v>=1: spikes.append(i);v=0.
    return {"spikes":spikes,"final_voltage":v,"model":"dimensionless leaky integrate-and-fire"}

def evaluate(expected,actual):
    if len(expected)!=len(actual) or not 0<len(expected)<=10000: raise ValueError("Invalid benchmark pairs")
    return {"accuracy":sum(a==b for a,b in zip(expected,actual))/len(expected),"sample_count":len(expected),"not_psychometric":True}

OPERATIONS={
"polynomial_roots":(polynomial_roots,["MATH-008"],"Real rational coefficients; exact polynomial roots"),
"cosine":(cosine,["MATH-063"],"Finite nonzero equal-length vectors"),
"graph_path":(graph_path,["MATH-016"],"Directed nonnegative weighted edges"),
"bayes":(bayes,["MATH-079"],"Binary hypothesis and evidence"),
"entropy":(entropy,["MATH-051"],"Normalized discrete distribution"),
"optimize":(optimize,["MATH-147"],"Continuous linear minimization, nonnegative variables, A x <= b"),
"verify_integer_bounds":(verify_integer_bounds,["MATH-145"],"Two bounded integers; satisfiability, not general proof"),
"lorenz":(lorenz,["MATH-002"],"Classical parameters; finite numerical trajectory"),
"leaky_neuron":(leaky_neuron,[],"Dimensionless Euler approximation; research model"),
"evaluate":(evaluate,[],"Exact-match benchmark; not IQ/EQ/AQ score")}
def execute(operation, arguments):
    if operation not in OPERATIONS or not isinstance(arguments,dict): raise ValueError("Unknown operation or invalid arguments")
    fn,refs,assumptions=OPERATIONS[operation]
    return {"operation":operation,"registry_references":refs,"assumptions":assumptions,"result":fn(**arguments),"kernel_version":"0.1.0"}
