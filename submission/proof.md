# A noncircular floating cylinder at perimetral density $1/N$

**Xinglang Zhang** (Independent Researcher) and **Zhiqing Cui** (HKUST)

Physics Commons PC-90360 | 19 December 2026 | Full solution for review

## 1. A counterexample

The answer is **no**. Take the following integers (the sizes matter, not just the ratio):
$$
\begin{aligned}
 N&=31558664627678479963689093710764477813701358984464,\\
 k&=45138252394037694230557669754410228396241873147242.
\end{aligned} \tag{1}
$$
We construct a real analytic strictly convex noncircular section of perimeter $2\pi$, with rotational symmetry of order $k$, and one fixed relative material density $\rho\in(0,1)$ such that in **every** orientation there is hydrostatic equilibrium and the waterline cuts off a shorter arc of length $2\pi/N$. The construction specifies $\rho$ as an area ratio in §6, not as $1/N$.

The larger-$N$ question comes from Asipchuk, Kosmakov and Zatitskii [1, §4]; see [2] for the precise physical formulation and earlier partial results. The proof uses the curvature equation for elastica under pressure [3, (55)–(56)]. It is related to Wegner's constant-distance construction [4, §6]. We prove a reduction for this equation that makes **one scalar test** sufficient for a constant chord at a prescribed offset. We then change the curvature amplitude to hit a reciprocal perimeter fraction exactly.

**Why these integers?** Put
$$
 \mu=\pi/N,\qquad x=k\mu,\qquad r=\frac{\sin x}{x},\qquad
 D=\frac{1-x\cot x}{\mu^2}.
$$
The needed numerical facts are just
$$
 4<x<5,\qquad -0.2173<r<-0.2172,\qquad
                   0.33118<D<0.33120. \tag{2}
$$
All decimal bounds in this paper are exact rationals. A short integer certificate is given in §7. In particular $\mu<10^{-48}$ and $1/k<\mu$.

At the circle the infinitesimal resonance would be $\tan(k\mu)=k\tan\mu$ [5, Theorem 7], or $D=(1-\mu\cot\mu)/\mu^2$ close to $1/3$. The shift needed in our construction is about $-A^2r^2/8$ for curvature amplitude $A$. This is why a small but nonzero detuning works. The search used multiples of convergents to $x_0/\pi$, where $\tan x_0=x_0$ and $\pi<x_0<3\pi/2$. No fact about this continued fraction is needed for the proof.

\newpage

## 2. A family with one prescribed high frequency

Take $1/2\le A\le3/4$. We prescribe the curvature as a function of arclength $s$ by $\kappa(s)=f(ks)$, where
$$
 f(t)=1+A\cos t+w(t),\qquad
 \kappa''+\kappa^3/2+\lambda\kappa=P. \tag{3}
$$
The real constants $\lambda,P$ will adjust with $A$. The function $w$ is even and $2\pi$-periodic with zero constant and first cosine coefficients. Write $[v]_0$ for the mean, $[v]_n$ for the coefficient of $\cos(nt)$ for $n\ge1$ (twice the mean against that cosine). Use the complete norm $\|v\|=\sum_{n\ge0}|[v]_n|$ on real absolutely summable cosine series. It dominates the supremum norm and is submultiplicative by the cosine product identity.

Set
$$
 a(w)=\frac{[f^3]_1}{2A},\qquad
 \lambda=k^2-a(w),\qquad P=\lambda+[f^3]_0/2 .
$$
The remaining equation is $w=\mathcal T(w)$, where for $n\ge2$,
$$
       [\mathcal T(w)]_n=
           \frac{[f^3/2-a(w)w]_n}{k^2(n^2-1)} . \tag{4}
$$
On the closed ball $\|w\|\le 2/k^2$ one has $\|f\|<2$, $|a|\le8$. Hence $\|\mathcal T(w)\|\le(4+16/k^2)/(3k^2)<2/k^2$. The cubic has Lipschitz constant at most 12 there; the numerator in (4) has Lipschitz constant at most $6+8+24/k^2<15$. This gives a uniform contraction and a unique fixed point in the ball depending continuously on $A$.

The denominator in (4) gives an absolutely converging twice differentiated series. Thus (3) holds classically and the solution is real analytic by the analytic ODE. It has
$$
            0<1/4-2/k^2\le \kappa(s)\le 7/4+2/k^2<2 .
$$
In particular this is a positive curvature family. Its fundamental coefficient is **exactly** $A$, not a linearized amplitude.

Let $\psi(s)=\int_0^s \kappa(v)\,dv$ and $\gamma(s)=\int_0^s e^{i\psi(v)}\,dv$ in complex coordinates. The resulting curves have unit speed. The tangent turns by $2\pi/k$ in each period $2\pi/k$ of $\kappa$. Thus the displacements over $k$ successive periods sum to zero, giving closure at $2\pi$, and translation by one period in $s$ acts on the curve by a rotation of angle $2\pi/k$ about a fixed center.

\newpage

**Simplicity and convexity.** For any starting point $s_0$, project $\gamma(s)-\gamma(s_0)$ on the left normal at $s_0$. The derivative is $\sin(\psi(s)-\psi(s_0))$, first positive and then negative over the circuit with a single intervening zero. The projection returns to zero at the end and is strictly positive in between. Thus the curve is simple and each tangent is a strict supporting line. It bounds a strictly convex domain, not a disk since its curvature is not constant.

## 3. Why the chord test reduces to one scalar

Write
$$
 \theta(s)=\frac{\psi(s+\mu)+\psi(s-\mu)}2,\qquad
 \alpha(s)=\frac{\psi(s+\mu)-\psi(s-\mu)}2.
$$
Set $y=\theta'$, $z=\alpha'$, so $\kappa(s\pm\mu)=y\pm z$. We have $0<\alpha<2\mu$ and $y>0$. We claim there are **constants** $a_1,a_2$ such that
$$
                         y=a_1\sin\alpha+a_2\cos\alpha . \tag{5}
$$
This is where (3) matters. Its first integral is
$$
                 (\kappa')^2=-\kappa^4/4-\lambda\kappa^2+2P\kappa+E.
$$
Average the ODE at the two shifts and subtract the first integrals, dividing the latter difference by four:
$$
 y''=P-\lambda y-\tfrac12 y^3-\tfrac32 yz^2,\qquad
 y'z'=z(P-\lambda y-\tfrac12 y^3-\tfrac12 yz^2).
$$
Consequently $y''z-y'z'=-yz^3$. In any open interval with $z\ne0$, differentiation with respect to $\alpha$ twice gives $d^2 y/d\alpha^2=-y$. Such an interval exists because the first sine coefficient of $z$ in variable $ks$ is $-A\sin x\ne0$. Now (5) follows globally by real analyticity of both sides. We did not divide by $z$ at its zeros.

If $a_2=0$, then $a_1>0$. The chord vector satisfies
$$
 \frac d{ds}\big(\gamma(s+\mu)-\gamma(s-\mu)\big)
       =2i\sin\alpha\,e^{i\theta}
       =\frac{2}{a_1}\frac d{ds}e^{i\theta}.
$$
The constant of integration is zero: shifting $s$ one curvature period rotates both vectors by $2\pi/k$. Hence the chord is $(2/a_1)e^{i\theta}$ for **every** $s$. This derivation of the sufficient condition is useful in view of the curvature relation in [4, (163)].

\newpage
## 4. An exact projection condition

Work in the variable $t=ks$ and regard the even functions $\alpha,y$ as functions of $t$. Set
$$
 b=\frac{\alpha}{\mu}=\frac1{2x}\int_{t-x}^{t+x} f(v)\,dv,\qquad
 y=\frac{f(t+x)+f(t-x)}2,\qquad B=Ar,\quad \Lambda=x\cot x=1-D\mu^2 .
$$
The two averaging multipliers on the first harmonic are $r$ and $\cos x$. In particular,
$$
 [b]_0=[y]_0=1,\quad [b]_1=B,\quad [y]_1=\Lambda B,\quad
 \|b-(1+B\cos t)\|\le 2/k^2. \tag{6}
$$
Put $S=\sin(\mu b)/\mu$, $C=\cos(\mu b)$ and
$$
                      F(A)=[y]_1[S]_0-[S]_1 .
$$
This is a continuous real function of $A$. By (5) and $[y]_0=1$ we have
$$
 F(A)=a_2\big([C]_1[S]_0-[C]_0[S]_1\big). \tag{7}
$$
The parenthesis is strictly positive. Indeed $0<b<2$, hence pointwise $|C-1|\le2\mu^2$ and $|S-b|\le 2\mu^2$. The parenthesis differs from $-B$ by at most $20\mu^2$ by taking means and twice the cosine means. Also $-B>0.1$ by (2). Thus an exact zero of $F$ suffices.

For $v=1+B\cos t$, Taylor's theorem and (6) give the uniform estimate
$$
 S=b-\frac{\mu^2}{6}v^3+R,\qquad \|R\|_\infty\le 5\mu^4 .
$$
Indeed the sine remainder divided by $\mu$ is at most $32\mu^4/120$, and the replacement in the cubic costs at most $12(2/k^2)\mu^2/6$. Note that **we keep $b$ itself in the linear term**: replacing its first harmonic by an uncontrolled approximation could spoil the detuning. Using $[v^3]_0=1+3B^2/2$ and $[v^3]_1=3B+3B^3/4$,
$$
 \left|\frac{F(A)}{\mu^2}
       - B\left(\frac13-\frac{B^2}8-D\right)\right|\le 20\mu^2 . \tag{8}
$$
In detail the leading terms before the last simplification are $-DB+([v^3]_1-\Lambda B[v^3]_0)/6$. The two remainders contribute at most $15\mu^2$ after division since $|\Lambda B|<1$. Replacing $\Lambda$ by one only inside the cubic expression costs less than $\mu^2$.

\newpage

## 5. The sign change

Let $p=0.2172$, $q=0.2173$, so $p<-r<q$. At $A=1/2$ the expression $B(1/3-B^2/8-D)$ is negative with magnitude at least
$$
 \frac p2\left(\frac13-0.33120-\frac{(q/2)^2}8\right)>0.00007.
$$
At $A=3/4$ it is positive with magnitude at least
$$
 \frac{3p}4\left(0.33118+\frac{(3p/4)^2}8-\frac13\right)>0.00007.
$$
Both inequalities use only rationals. By (8) the exact function changes sign. For definiteness choose $A_*$ to be the **least** zero of $F$ in the closed interval $[1/2,3/4]$. This choice is well defined by compactness and continuity. It specifies a single curve by the contraction (4) and the two integrations in §2. We do not require uniqueness of the scalar root. The second check in §8 avoids the projection of sine altogether.

## 6. Area fraction and zero torque

Use this curve with $A=A_*$, and denote its closed domain by $K$, of area $|K|$ and centroid $G$. Let $e=e^{i\theta}$ be the unit chord direction, $u=i e$ the upward unit normal, $M$ the midpoint and $l=2/a_1$ the chord length. Then
$$
          M'=\cos\alpha\,e,\qquad u'=-y e .
$$
In particular $M'$ has no normal component. Since $\theta'=y>0$ and $\theta$ advances by $2\pi$ per circuit, $u$ takes every unit direction exactly once.

Take the portion $K_s=K\cap\{X:u\cdot X\le u\cdot M\}$. Its arc is the one from $\gamma(s-\mu)$ to $\gamma(s+\mu)$ in the positive arclength direction. Indeed the starting tangent makes angle $-\alpha$ with the chord, so it enters the indicated lower side; strict convexity excludes any other intersections. The endpoints are transverse and the arc has length $2\mu$, exactly $1/N$ of the perimeter. Both sides have positive area.

At $M+v e$, the normal velocity of the moving waterline is
$$
     (u\cdot M)'-u'\cdot(M+ve)=yv.
$$
Integrate this speed along the chord: its integral vanishes, so $|K_s|=V$ is independent of $s$. Thus fix the material-to-liquid density ratio to be
$$
                            \rho=\frac{|K_0|}{|K|}.
$$

\newpage

This is an exact prescription of a fixed number in $(0,1)$. If desired it involves only definite integrals: with $[v,w]$ denoting the oriented area determinant, twice the numerator is
$$
 \int_{-\mu}^{\mu}[\gamma(t)-\gamma(-\mu),\gamma'(t)]\,dt
$$
and twice the denominator is the analogous integral over $[0,2\pi]$ based at $\gamma(0)$. At this $\rho$ the unique buoyancy offset in direction $u$ is $u\cdot M$ since the cut area increases strictly between the supporting lines.

**Size check.** In fact $\mu^3/60<\rho<\mu^3$. In the integral for twice the numerator the integrand expands to a double integral of $\sin(\psi(t)-\psi(v))$ on $-\mu<v<t<\mu$. It lies between $(t-v)/10$ and $2(t-v)$ there since $1/5<\kappa<2$ and the turns are less than $4\mu$. This gives $\mu^3/15<V<4\mu^3/3$. For the total area, integrating the nonconstant cosine modes in §2 gives $|\psi(t)-t|<1/k$ everywhere. Thus $\gamma$ and its tangent are within $2\pi/k$ and $1/k$ respectively of those of the unit circle based at the origin with initial tangent 1. The area formula gives $\big||K|-\pi\big|\le\pi(2\pi+2)/k$, in particular $3<|K|<4$.

With $C_s$ the centroid of the immersed part, differentiation of the first moment gives
$$
 V C_s'=\int_{-l/2}^{l/2}(M+ve)yv\,dv
           =\frac{l^3}{12}y e=-\frac{l^3}{12}u' .
$$
Both first variations follow by the swept-strip formula at the straight edge: the fixed boundary has zero velocity, and the endpoint triangles have second-order area by transversality. Hence $C_s+(l^3/(12V))u$ is a fixed point in the plane. It transforms under the same rotation as $C_s$ when $s$ advances by $2\pi/k$, and so must equal the rotation center. That center is also $G$ by symmetry of $K$. Therefore $C_s-G$ is parallel to $u$ for every orientation, exactly the torque condition. This last step matters: a constant displaced area by itself would not locate the center of mass.

This proves the claimed counterexample, subject only to the elementary enclosures (2). It disproves the universal implication for integers $N\ge7$. It gives no claim of a smallest exceptional integer, of stability in other degrees of freedom or of a prescribed value of $\rho$ independent of the construction.

## 7. Exact arithmetic certificate for (2)

The attached **integers.py** uses integers and rational comparisons only. Here are also bounds with which to verify (2) directly. Use
$$
 \pi=16\arctan(1/5)-4\arctan(1/239).
$$
For each arctangent keep terms indexed 0 through 129 of the alternating odd-power series. Enclose the positive remainder by the next term. Compute
$$
 x=\pi k/N,\quad y=\pi(3N-2k)/(2N)=3\pi/2-x,\qquad 0<y<1.
$$
For $\sin y$ and $\cos y$ use terms 0 through 59 of their alternating series, again enclosing the positive remainder by the next term.

\newpage
Then $-r=\cos y/x$ and $D=N^2(1-x\sin y/\cos y)/\pi^2$. With all divisions rounded outwards on the grid of step $10^{-160}$, the following are the integer lower endpoints after rounding to a coarser grid of step $10^{-50}$. The upper endpoint is one unit larger on this coarser grid:
$$
 \begin{array}{c|r}
       & \text{lower endpoint in units of }10^{-50}\\ \hline
 -r&21723362821122165740827932556247073422304491543558\\
 D&33119052591799445327371626074538154373452841441800
 \end{array}
$$
The code checks (2) directly on the finer intervals. The loss of about 100 decimal places in forming $D$ is the reason for the working precision. Reducing the fraction $k/N$ before using its denominator in $D$ would give the wrong scale.

## 8. Independent test using a midpoint

This section is optional. By evenness, at $s=0$ we have $z=0$, $z'=k f'(x)$, $y''=k^2 f''(x)$ and $\alpha=\beta:=k^{-1}\int_0^x f(t)\,dt$. Differentiating (5) twice gives the identity
$$
 a_2 f'(x)=f(x) f'(x)\cos\beta-k f''(x)\sin\beta=:\Phi(f).
$$
It uses no division. We can test the sign of the right hand side at both amplitudes with only one iteration of (4).

Indeed put
$$
 f_1(t)=1+A\cos t+\frac{A^2}{4k^2}\cos(2t)+\frac{A^3}{64k^2}\cos(3t).
$$
The last two terms are exactly $\mathcal T(0)$. In the estimates of §2, multiplying each coefficient of $\mathcal T(w)-\mathcal T(0)$ by $n^2$ replaces $1/3$ by $4/3$ in the Lipschitz bound. Thus
$$
 \max_{0\le j\le 2}\|f^{(j)}-f_1^{(j)}\|_\infty
 \le (4/3)15(2/k^2)/k^2=40/k^4 .
$$
All derivatives through order two of both functions have absolute value at most 2. The two angles differ by at most $40\mu/k^4$, and $k|\sin\beta|\le 2x<10$. Therefore
$$
                 |\Phi(f)-\Phi(f_1)|\le 10000/k^4
$$
by the product rule for differences and the unit Lipschitz bounds on sine and cosine.

\newpage

**midpoint.py** evaluates $\Phi(f_1)$ and $f_1'(x)$ using directed balls at 640 and 896 bits. At both amplitudes $f_1'(x)>0.4$ and $f'(x)>0$ (also immediate from $-A\sin x$ and the derivative bounds). The results, including the analytic error above, give
$$
 \Phi(f)/\mu^2<-0.0002\quad(A=1/2),\qquad
 \Phi(f)/\mu^2>0.0002\quad(A=3/4).
$$
The midpoint approach thus independently gives a sign change of $a_2$. In either proof the angle shift is exactly $\mu=\pi/N$ in the arclength parameter throughout. No assertion of constancy between sampled directions is needed.

## 9. Context

The earlier tests in [2] exclude every $7\le N\le5000$ and a set of natural density one. A single counterexample is consistent with both results. The criterion in [5] is infinitesimal, whereas our amplitude is bounded away from zero. The use of a single Fourier coefficient in §4 is related to [6] and the near-resonance test in [2]. Its sufficiency here rests on (5), which we only assert for this particular family. We have not assumed that every floating body satisfies a pressure-elastica equation.

## References

[1] O. Asipchuk, M. Kosmakov and P. Zatitskii, [Rigidity in the Planar Ulam Floating Body Problem with Perimetral Density 1/6](https://arxiv.org/pdf/2604.10330v1#page=14), §4.

[2] X. Zhang and Z. Cui, [Physics Commons PC-90360, proposal #3348](https://github.com/OpenRSI-Foundation/physics-commons/issues/3348), December 2026. [Waterlines cutting off one part in N of the perimeter](https://github.com/DelicateNorman/reciprocal-waterlines/blob/0902fbd79ef85475a8bc1ea160eb9201e17f96bf/proof.md), §§1, 3–8.

[3] F. Wegner, [From Elastica to Floating Bodies of Equilibrium](https://arxiv.org/pdf/1909.12596v4), §3.3, equations (55)–(56).

[4] F. Wegner, [Floating Bodies of Equilibrium in 2D, the Tire Track Problem and Electrons in a Parabolic Magnetic Field](https://arxiv.org/pdf/physics/0701241v3), introduction, §§6.1, 6.3–6.5, particularly (163).

[5] S. Tabachnikov, [Tire track geometry: variations on a theme](https://arxiv.org/pdf/math/0405445v1), Theorems 1 and 7.

[6] O. Asipchuk and M. Kosmakov, [Fourier Harmonics and Pentagonal Rigidity in the Planar Ulam Floating Body Problem](https://arxiv.org/pdf/2611.18381v1), §§2, 4.
