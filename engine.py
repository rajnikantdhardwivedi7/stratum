from packages.common.models import Signal

def generate_signal(timestamp,symbol,prediction,confidence,model_version,upper=0.001,lower=-0.001,long_only=False):
    if prediction>upper: s="BUY" if long_only else "LONG"
    elif prediction<lower: s="SELL" if long_only else "SHORT"
    else: s="HOLD" if long_only else "NEUTRAL"
    return Signal(timestamp,symbol,float(prediction),None if confidence is None else float(confidence),s,model_version)
