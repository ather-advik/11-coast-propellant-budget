import argparse, json
from . import solve
p=argparse.ArgumentParser(description='Compute propellant fraction from ideal delta-v and exhaust velocity.')
p.add_argument("payload",help="JSON object of function inputs")
a=p.parse_args()
print(json.dumps(solve(**json.loads(a.payload)),indent=2))
