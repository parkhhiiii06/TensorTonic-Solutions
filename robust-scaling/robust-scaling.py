def robust_scaling(values: list) -> list:
    """
    Returns values centered by the median and scaled by the interquartile range.
    """
    # Write code here
    def median(arr):
        arr= sorted(arr)
        n= len(arr)
        mid=n//2
        if n%2==0 :
            return (arr[mid]+arr[mid-1])/2
        else :
            return arr[mid]

    def robust_scale(values):
        s=sorted(values)
        n=len(s)
        mid=n//2

        lower= s[:mid]
        if n%2==1 :
            upper= s[mid+1:]
        else :
            upper= s[mid:]

        if len(lower)==0 or len(upper)==0 :
            iqr=0
        else :
            iqr= median(upper)-median(lower)

        q2= median(s)    
        result = []
        for v in values:
            if iqr==0:
                ans=v-q2
                result.append(ans)

            else:
                ans=(v-q2)/(iqr)
                result.append(ans)
            

        return result    
        
    return robust_scale(values)    
    
    pass