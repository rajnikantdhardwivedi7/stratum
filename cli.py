import argparse
from packages.data.providers import SyntheticProvider
from packages.data.validation import validate_ohlcv
from packages.features.engineering import build_features

def main():
    p=argparse.ArgumentParser(prog="stratum"); sub=p.add_subparsers(dest="group")
    for name in ["data","features","model","predict","backtest","risk","experiment","system"]: sub.add_parser(name).add_subparsers(dest="action")
    a=p.parse_args()
    if a.group=="system": print("STRATUM system check: OK (core packages available)")
    elif a.group=="data": print(validate_ohlcv(SyntheticProvider().get_historical_prices("DEMO",periods=10)).tail())
    elif a.group=="features": print(build_features(SyntheticProvider().get_historical_prices("DEMO",periods=100)).tail())
    else: print(f"{a.group or 'help'} command scaffold ready")

if __name__=="__main__": main()
