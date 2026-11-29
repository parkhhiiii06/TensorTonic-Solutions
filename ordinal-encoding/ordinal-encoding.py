def ordinal_encoding(values: list, ordering: list) -> list:
    """
    Returns the ordinal index of every input value.
    """
    # Write code here
    result = []
    for v in values :
        rank = ordering.index(v)
        result.append(rank)
        
    return result