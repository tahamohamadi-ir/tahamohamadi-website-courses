"""Small deterministic pilot; standard library only."""
def fit(x, y):
    if len(x) != len(y) or len(x) < 2:
        raise ValueError("equal lengths >= 2 required")
    mx, my = sum(x)/len(x), sum(y)/len(y)
    denom = sum((v-mx)**2 for v in x)
    if denom == 0:
        raise ValueError("x must have nonzero variance")
    slope = sum((a-mx)*(b-my) for a,b in zip(x,y))/denom
    intercept = my-slope*mx
    sse = sum((b-(slope*a+intercept))**2 for a,b in zip(x,y))
    return {"slope": slope, "intercept": intercept, "sse": sse}

if __name__ == "__main__":
    print(fit([0,1,2], [1,3,5]))
