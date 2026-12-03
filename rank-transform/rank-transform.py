def rank_transform(values: list) -> list:
    """
    Returns the one-based average rank of every value.
    """
    # Write code here
    s= sorted(values)
    result=[]
    for v in values :
        
        rank=(s.index(v)+1+s.index(v)+s.count(v))/2
        result.append(rank)
    return result    
        
        
    pass