import argparse
from orders import place_order

parser = argparse.ArgumentParser()

parser.add_argument("--symbol", required=True)
parser.add_argument("--side", required=True)
parser.add_argument("--type", required=True)
parser.add_argument("--quantity", required=True)
parser.add_argument("--price")

args = parser.parse_args()

result = place_order(
    args.symbol,
    args.side,
    args.type,
    args.quantity,
    args.price
)

print(result)