# [[Mathematical Capability Kernel]]
Install from this directory: `python -m pip install -e '.[test,api,mcp]'`.
Run `pytest`, then `math-os bayes '{"prior":0.5,"likelihood":0.8,"false_positive":0.2}'`.
SDK: import execute from math_kernel. MCP: python -m math_kernel.mcp_server (stdio). API: set MATH_OS_API_TOKEN securely, then uvicorn math_kernel.api:app --host 127.0.0.1.
Ten bounded operations cover symbolic roots, numerical similarity, graph paths, Bayesian inference, entropy, linear optimization, integer constraints, Lorenz simulation, a simple neuron model and exact-match evaluation. Registry references are contextual, not proof of equivalence.
Integration: ORB and Company Brain consume the same result envelope; actual remote wiring requires authorized endpoint configuration. Venture consumers may use graph paths for routing, optimization for allocation and probability for uncertainty; validate domain assumptions before use.
Status: initial implementation and test fixtures; no execution evidence yet. Not production hardened. Add request-size limits, isolated workers, rate limits, authentication integration and resource controls before network exposure.
