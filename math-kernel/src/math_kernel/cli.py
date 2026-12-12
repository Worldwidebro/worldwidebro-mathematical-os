import argparse,json
from .kernel import execute,OPERATIONS
def main():
    p=argparse.ArgumentParser()
    p.add_argument("operation",choices=list(OPERATIONS))
    p.add_argument("arguments",help="JSON object")
    a=p.parse_args()
    try: print(json.dumps(execute(a.operation,json.loads(a.arguments)),allow_nan=False))
    except Exception as e: p.exit(2,json.dumps({"error":str(e)})+"\n")
if __name__=="__main__": main()
