import math

def log_transform(values: list) -> list:
    """
    Returns the log1p-transformed values. Rounding to four decimals is optional.
    """
    # Write code here
    result = []
    for v in values :
        v=math.log1p(v)
        result.append(v)
        
    return result