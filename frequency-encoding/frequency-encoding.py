def frequency_encoding(values: list) -> list:
    """
    Returns the relative frequency of every input value.
    """
    # Write code here
    result = []
    n= len(values)
    for v in values:
        result.append(values.count(v)/n)

    return result    
    