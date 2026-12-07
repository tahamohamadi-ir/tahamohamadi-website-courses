# Answer key

2 points for setup, 3 for correct reasoning and conclusion. Equivalent rigorous answers accepted.

1. Base 8=8. Step k(3k+5)+6(k+1)+2=3k²+11k+8=(k+1)(3k+8).

2. Base zero. If 5^k−1=4t, then 5^(k+1)−1=5(5^k−1)+4=4(5t+1).

3. Bases 12=4+4+4, 13=4+4+5, 14=4+5+5, 15=5+5+5. For n≥16, n−4≥12 is smaller; add a 4.

4. Zero is the empty sum. For least counterexample n>0, write n=2t+r with r∈{0,1}, t<n. Represent t; doubling raises exponents by one and r=1 adds 2^0. Contradiction.

5. 3,10,24,52. cₙ=7×2^n−4; base 3 and step 2(7×2^k−4)+4=7×2^(k+1)−4.

6. Leaf: 0 edges and I=0. Constructor: E=E₁+E₂+2=2(I₁+I₂+1)=2I.

7. Rank n decreases to zero. Base 0!=1; assume Fact(k)=k!, step Fact(k+1)=(k+1)k!=(k+1)!; termination and postcondition hold in the abstract model.

8. Index increases forever and cannot reach zero. F(n)=F(n−1) for n>0 terminates with rank n and returns zero; this is a different definition, not an equivalence proof.
