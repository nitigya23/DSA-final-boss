#best time to buy and sell stock

def buySell(prices:list[int]):
    n=len(prices)
    max_profit=0
    for i in range(0,n):
        for j in range(1+1,n):
            if prices[j] > prices[i]:
                p=prices[j]-prices[i]
                max_profit=max(max_profit,p)
    return 
    
prices=[7,1,3,4,6,5]
best_time=buySell(prices)
print(best_time)