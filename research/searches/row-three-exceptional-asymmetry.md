# Asymmetric pentagon against the exceptional unit-flank hexagon

The locked sample \(t=1001/1000\) cannot tile the plane. The two full contacts inherited from the periodic parent survive. Releasing the third seam forces a \(72^\circ\) fill whose unit flank overruns the shorter reflected hexagon flank and leaves \(18^\circ\). The same obstruction occurs in the only other labeled center that passes the initial endpoint test.

## Exact tiles and parent

Put \(z=\exp(\pi i/10)\), \(\phi=z^2+z^{-2}\), and write \([x,y]=\operatorname{Im}(\bar x y)\). Number vertices and edges from zero. The heading words are \((0,4,8,12,16)\) and \((0,4,5,7,13,15)\), in units of \(18^\circ\). Set
\[
 u=z^4+z^{15},\quad a=1+z^7+z^{13},\quad
 g=-[u,a]/[u,z^5],\quad b=-(a+gz^5)/u,\quad d=(g-t)/\phi .
\]
The walks from zero use lengths \(P=(1,t,g,1-d,g+(t-1)/\phi)\) and \(Q=(1,b,g,1,1,b)\). The geometric replay verifies positivity, real lengths, closure, and strict support of every native edge. In particular \(0<b<1\). These \(g,b\) are the unique fixed exceptional hexagon lengths obtained by imposing \(c=1\) in the native closure. At \(t=1\) this hexagon belongs to the eight-face glide/half-turn cell verified in the [slot 019 hostile review](../reviews/slot-019-reversed-flank-classification-hostile-2026-12-02.md#assembly-at-the-exceptional-metric).

## Positive patches and the lost contact

A pose \(P_iD@h\) or \(P_iR@h\) puts vertex \(i\) at the named site with its sector beginning on ray \(h\) and sweeping counterclockwise. \(D\) and \(R\) denote direct and reflected poses. Use \(Q_2D@5,Q_0R@14,P_2R@19\) at zero. The two full contacts end at \(B=bz^{14}\) and \(G=gz^5\). On ray 19 the hexagon ends at \(U=z^{19}\), while the pentagon continues to \(E=tz^{19}\). The second center to check replaces the last pose by \(P_3D@19\), changing \(E\) to \((1-d)z^{19}\) and retaining \(B,G,U\).

For each center, the only angular fills at \(U\) are \(Q_4D@15,Q_4R@15\). Both have unit flanks, with far ends \(X=U+z^{15}\) and \(Y=U+z^{19}\). Each packs with the three base tiles. In the resulting four-tile patch the gaps at \(X,Y,E\) are \((5,12),(17,12),(19,4)\), given as (starting ray, angular size). The reflected \(Q_0R\)s