import pytest
from math_kernel import execute
def run(op,**kw): return execute(op,kw)["result"]
def test_roots(): assert set(run("polynomial_roots",coefficients=[1,0,-4])["roots"])=={"-2","2"}
def test_cosine(): assert run("cosine",a=[1,0],b=[0,1])["similarity"]==0
def test_graph(): assert run("graph_path",edges=[["a","b",2],["b","c",1],["a","c",5]],source="a",target="c")["cost"]==3
def test_bayes(): assert run("bayes",prior=.5,likelihood=.8,false_positive=.2)["posterior"]==pytest.approx(.8)
def test_entropy(): assert run("entropy",probabilities=[.5,.5])["bits"]==pytest.approx(1)
def test_optimize(): assert run("optimize",c=[-1],A=[[1]],b=[3])["objective"]==pytest.approx(-3)
def test_verify(): assert run("verify_integer_bounds",lower=0,upper=2,minimum_sum=5)["status"]=="unsat"
def test_lorenz(): assert len(run("lorenz",initial=[1,1,1])["states"])==101
def test_neuron(): assert run("leaky_neuron",current=0)["spikes"]==[]
def test_evaluate(): assert run("evaluate",expected=[1,2],actual=[1,3])["accuracy"]==.5
def test_reject():
    with pytest.raises(ValueError): run("bayes",prior=2,likelihood=.5,false_positive=.5)
    with pytest.raises(ValueError): run("unknown")
