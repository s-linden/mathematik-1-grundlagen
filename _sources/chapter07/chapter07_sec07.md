# Übungen zum Selbststudium

```{admonition} Übung 7.1
:class: miniexercise
Berechnen Sie die Determinanten der folgenden Matrizen:

**a)** $\displaystyle\mathbf{A}=\begin{pmatrix} 4 & 2 & 1 \\ -2 & 1 & 0 \\ 1 & 0 & 5 \end{pmatrix}$

**b)** $\displaystyle\mathbf{B}=\begin{pmatrix} -1 & 3 & 1 \\ 1 & 1 & 1 \\ -2 & 18 & 8 \end{pmatrix}$
```

````{admonition} Lösung
:class: miniexercise, toggle

**a)** $\det(\mathbf{A})=39$

**b)** $\det(\mathbf{B})=0$

```{dropdown} Lösungsweg
**a)**

Mit der Regel von Sarrus (Hauptdiagonalen addieren, Nebendiagonalen abziehen):

$$
\begin{aligned}
\det(\mathbf{A})&=4\cdot1\cdot5+2\cdot0\cdot1+1\cdot(-2)\cdot0-1\cdot1\cdot1-0\cdot0\cdot4-5\cdot(-2)\cdot2 \\
&=20+0+0-1-0+20=39
\end{aligned}
$$

**b)**

Mit der Regel von Sarrus:

$$
\begin{aligned}
\det(\mathbf{B})&=(-1)\cdot1\cdot8+3\cdot1\cdot(-2)+1\cdot1\cdot18 \\
&\quad-(-2)\cdot1\cdot1-18\cdot1\cdot(-1)-8\cdot1\cdot3 \\
&=-8-6+18+2+18-24=0
\end{aligned}
$$
```
````

```{admonition} Übung 7.2
:class: miniexercise
Berechnen Sie, wenn möglich, die inverse Matrix zu folgenden Matrizen:

**a)** $\mathbf{A}=\begin{pmatrix} 1 & 2 \\ 0 & 1 \end{pmatrix}$

**b)** $\mathbf{B}=\begin{pmatrix} 2 & 3 \\ -1 & -2 \end{pmatrix}$

**c)** $\mathbf{C}=\begin{pmatrix} 3 & 3 \\ -1 & -1 \end{pmatrix}$
```

````{admonition} Lösung
:class: miniexercise, toggle

**a)** $\displaystyle\mathbf{A}^{-1}=\begin{pmatrix} 1 & -2 \\ 0 & 1 \end{pmatrix}$

**b)** $\displaystyle\mathbf{B}^{-1}=\begin{pmatrix} 2 & 3 \\ -1 & -2 \end{pmatrix}$

**c)** $\mathbf{C}^{-1}$ existiert nicht, da $\det(\mathbf{C})=0$.

```{dropdown} Lösungsweg
**a)**

$$\mathbf{A}^{-1}=\frac{1}{\det(\mathbf{A})}\cdot\begin{pmatrix} 1 & -2 \\ 0 & 1 \end{pmatrix}=\frac{1}{1\cdot1-0\cdot2}\cdot\begin{pmatrix} 1 & -2 \\ 0 & 1 \end{pmatrix}=\begin{pmatrix} 1 & -2 \\ 0 & 1 \end{pmatrix}$$

**b)**

$$\mathbf{B}^{-1}=\frac{1}{\det(\mathbf{B})}\cdot\begin{pmatrix} -2 & -3 \\ 1 & 2 \end{pmatrix}=\frac{1}{2\cdot(-2)-(-1\cdot3)}\cdot\begin{pmatrix} -2 & -3 \\ 1 & 2 \end{pmatrix}=-1\cdot\begin{pmatrix} -2 & -3 \\ 1 & 2 \end{pmatrix}=\begin{pmatrix} 2 & 3 \\ -1 & -2 \end{pmatrix}$$

**c)**

$\det(\mathbf{C})=3\cdot(-1)-(-1\cdot3)={\color{red} 0}\ \Rightarrow\ \mathbf{C}^{-1}$ existiert nicht.
```
````

```{admonition} Übung 7.3
:class: miniexercise
Ein Vektor $\vec{a}$ wurde aus Versehen mit der Rotationsmatrix

$$\mathbf{R}=\begin{pmatrix} \cos\varphi & -\sin\varphi & 0 \\ \sin\varphi & \cos\varphi & 0 \\ 0 & 0 & 1 \end{pmatrix}$$

um den Winkel $\varphi=30^\circ$ um die $3$-Achse gedreht. Er hat nun die Komponenten

$$\vec{a}_\mathrm{rot}=\begin{pmatrix} \sqrt{3} \\ 1 \\ 1 \end{pmatrix}.$$

**a)** Geben Sie die Matrix an, mit der der Vektor zurückgedreht wird.

**b)** Drehen Sie ihn zurück und geben Sie die Komponenten des ursprünglichen Vektors $\vec{a}$ an.
```

````{admonition} Lösung
:class: miniexercise, toggle

**a)** $\displaystyle\mathbf{R}_{30^\circ}^{-1}=\frac{1}{2}\begin{pmatrix} \sqrt{3} & 1 & 0 \\ -1 & \sqrt{3} & 0 \\ 0 & 0 & 2 \end{pmatrix}$

**b)** $\displaystyle\vec{a}=\begin{pmatrix} 2 \\ 0 \\ 1 \end{pmatrix}$

```{dropdown} Lösungsweg
**a)**

Zurückdrehen heißt, um den Winkel $-\varphi=-30^\circ$ um die $3$-Achse zu drehen. Wir setzen also $-\varphi$ in die Rotationsmatrix ein und nutzen $\cos(-\varphi)=\cos\varphi$ und $\sin(-\varphi)=-\sin\varphi$:

$$\mathbf{R}_{30^\circ}^{-1}=\begin{pmatrix} \cos(-\varphi) & -\sin(-\varphi) & 0 \\ \sin(-\varphi) & \cos(-\varphi) & 0 \\ 0 & 0 & 1 \end{pmatrix}=\begin{pmatrix} \cos\varphi & \sin\varphi & 0 \\ -\sin\varphi & \cos\varphi & 0 \\ 0 & 0 & 1 \end{pmatrix}.$$

Mit $\cos 30^\circ=\frac{\sqrt{3}}{2}$ und $\sin 30^\circ=\frac{1}{2}$ erhalten wir

$$\mathbf{R}_{30^\circ}^{-1}=\begin{pmatrix} \frac{\sqrt{3}}{2} & \frac{1}{2} & 0 \\ -\frac{1}{2} & \frac{\sqrt{3}}{2} & 0 \\ 0 & 0 & 1 \end{pmatrix}.$$

Alternativer Lösungsweg: Rotationsmatrizen sind orthogonal. Für orthogonale Matrizen ist die Inverse gleich der Transponierten, also $\mathbf{R}_{30^\circ}^{-1}=\mathbf{R}_{30^\circ}^T$. Wir vertauschen deshalb Zeilen und Spalten von $\mathbf{R}$:

$$\mathbf{R}_{30^\circ}^{-1}=\mathbf{R}_{30^\circ}^T=\begin{pmatrix} \cos\varphi & \sin\varphi & 0 \\ -\sin\varphi & \cos\varphi & 0 \\ 0 & 0 & 1 \end{pmatrix}=\begin{pmatrix} \frac{\sqrt{3}}{2} & \frac{1}{2} & 0 \\ -\frac{1}{2} & \frac{\sqrt{3}}{2} & 0 \\ 0 & 0 & 1 \end{pmatrix}.$$

**b)**

$$\vec{a}=\mathbf{R}_{30^\circ}^{-1}\cdot\vec{a}_\mathrm{rot}=\begin{pmatrix} \frac{\sqrt{3}}{2} & \frac{1}{2} & 0 \\ -\frac{1}{2} & \frac{\sqrt{3}}{2} & 0 \\ 0 & 0 & 1 \end{pmatrix}\cdot\begin{pmatrix} \sqrt{3} \\ 1 \\ 1 \end{pmatrix}=\begin{pmatrix} \frac{\sqrt{3}}{2}\cdot\sqrt{3}+\frac{1}{2}\cdot 1+0\cdot 1 \\ -\frac{1}{2}\cdot\sqrt{3}+\frac{\sqrt{3}}{2}\cdot 1+0\cdot 1 \\ 0\cdot\sqrt{3}+0\cdot 1+1\cdot 1 \end{pmatrix}=\begin{pmatrix} \frac{3}{2}+\frac{1}{2} \\ 0 \\ 1 \end{pmatrix}=\begin{pmatrix} 2 \\ 0 \\ 1 \end{pmatrix}$$
```
````

```{admonition} Übung 7.4
:class: miniexercise
Bestimmen Sie die Eigenwerte und Eigenvektoren für folgende Matrizen:

**a)** $\mathbf{A}=\begin{pmatrix} 1 & 2 \\ 2 & -2 \end{pmatrix}$

**b)** $\mathbf{B}=\begin{pmatrix} -3 & -3 & -3 \\ -3 & 1 & -1 \\ -3 & -1 & 1 \end{pmatrix}$

Hinweis: Nutzen Sie Computer-Unterstützung, um die kubische Gleichung in 7.4 b) zu lösen.
```

````{admonition} Lösung
:class: miniexercise, toggle

**a)** $\lambda_1=-3$, $\lambda_2=2$

Eigenvektor zu $\lambda_1$: $\vec{v}_1=s\cdot\begin{pmatrix} 1 \\ -2 \end{pmatrix}$.

Eigenvektor zu $\lambda_2$: $\vec{v}_2=t\cdot\begin{pmatrix} 2 \\ 1 \end{pmatrix}$.

**b)** $\lambda_1=-6$, $\lambda_2=2$, $\lambda_3=3$

Eigenvektor zu $\lambda_1$: $\vec{v}_1=r\cdot\begin{pmatrix} 2 \\ 1 \\ 1 \end{pmatrix}$.

Eigenvektor zu $\lambda_2$: $\vec{v}_2=s\cdot\begin{pmatrix} 0 \\ 1 \\ -1 \end{pmatrix}$.

Eigenvektor zu $\lambda_3$: $\vec{v}_3=t\cdot\begin{pmatrix} -1 \\ 1 \\ 1 \end{pmatrix}$.

```{dropdown} Lösungsweg
**a)**

$$\mathbf{A}=\begin{pmatrix} 1 & 2 \\ 2 & -2 \end{pmatrix}$$

charakteristische Gleichung:

$$
\begin{aligned}
0&=\left|\mathbf{A}-\lambda\cdot\mathbf{E}\right|=\begin{vmatrix} 1-\lambda & 2 \\ 2 & -2-\lambda \end{vmatrix}=(1-\lambda)(-2-\lambda)-4=-2-\lambda+2\lambda+{\lambda}^{2}-4=-6+\lambda+{\lambda}^{2} \\
&=(\lambda+3)(\lambda-2)
\end{aligned}
$$

Lösung: ${\lambda}_{1}=-3\,,\,{\lambda}_{2}=2$ sind die Eigenwerte.

Für Eigenvektoren zum EW ${\lambda}_{i}$ gilt:

$$(\mathbf{A}-{\lambda}_{i}\mathbf{E})\begin{pmatrix} {v}_{i1} \\ {v}_{i2} \end{pmatrix}=\vec{0}\Rightarrow\,\begin{array}{lrcl} (1-{\lambda}_{i}){v}_{i1} & +2{v}_{i2} & = & 0 \\ 2{v}_{i1} & +(-2-{\lambda}_{i}){v}_{i2} & = & 0 \end{array}$$

Für

$${\lambda}_{1}=-3:\quad\begin{array}{lrcl} 4{v}_{11} & +2{v}_{12} & = & 0 \\ 2{v}_{11} & +{v}_{12} & = & 0 \end{array}$$

Die erste Gleichung ist das doppelte der zweiten. Die zweite Gleichung reicht aus. Wir wählen ${v}_{11}=1$ und erhalten damit ${v}_{12}=-2{v}_{11}=-2$.

Ein EV zu ${\lambda}_{1}$ ist damit $\vec{v}_{1}=\begin{pmatrix} 1 \\ -2 \end{pmatrix}$.

Für

$${\lambda}_{2}=2:\quad\begin{array}{lrcl} -{v}_{21} & +2{v}_{22} & = & 0 \\ 2{v}_{21} & -4{v}_{22} & = & 0 \end{array}$$

Die zweite Gleichung folgt aus der ersten durch Multiplikation mit -2. Die erste reicht also aus. Um im Ergebnis ganze Zahlen zu erhalten, wählen wir ${v}_{21}=2$.

Damit erhalten wir ${v}_{22}={v}_{21}/2=1$. Ein EV zu ${\lambda}_{2}$ ist damit $\vec{v}_{2}=\begin{pmatrix} 2 \\ 1 \end{pmatrix}$.

**b)**

$$\mathbf{B}=\begin{pmatrix} -3 & -3 & -3 \\ -3 & 1 & -1 \\ -3 & -1 & 1 \end{pmatrix}$$

Charakteristische Gleichung:

$$
\begin{aligned}
0&=\left|\mathbf{B}-\lambda\mathbf{E}\right|=\begin{vmatrix} -3-\lambda & -3 & -3 \\ -3 & 1-\lambda & -1 \\ -3 & -1 & 1-\lambda \end{vmatrix} \\
&=(-3-\lambda)(1-\lambda)(1-\lambda)+(-3)(-1)(-3)+(-3)(-3)(-1) \\
&-\left[ (-3)(1-\lambda)(-3)+(-1)(-1)(-3-\lambda)+(1-\lambda)(-3)(-3) \right] \\
&=(-3-\lambda){(1-\lambda)}^{2}-9-9-9(1-\lambda)-(-3-\lambda)-9(1-\lambda) \\
&=(-3-\lambda){(1-\lambda)}^{2}-18-9+9\lambda+3+\lambda-9+9\lambda \\
&=(-3-\lambda)(1-2\lambda+{\lambda}^{2})-33+19\lambda \\
&={\color{red} -3}+{\color{green} 6\lambda}-{\color{blue} {3\lambda}^{2}}-{\color{green} \lambda}+{\color{blue} {2\lambda}^{2}}-{\lambda}^{3}-{\color{red} 33}+{\color{green} 19\lambda}=-{\lambda}^{3}-{\lambda}^{2}+24\lambda-36
\end{aligned}
$$

Gleichung mithilfe von zum Beispiel wolframalpha.com lösen:

$${\lambda}_{1}=-6,\quad{\lambda}_{2}=2,\quad{\lambda}_{3}=3$$

Für Eigenvektoren zum EW ${\lambda}_{i}$ gilt:

$$(\mathbf{B}-\lambda\mathbf{E})\begin{pmatrix} {v}_{i1} \\ {v}_{i2} \\ {v}_{i3} \end{pmatrix}=\vec{0}\Rightarrow\,\begin{array}{llrcl} (-3-{\lambda}_{i}){v}_{i1} & -3{v}_{i2} & -3{v}_{i3} & = & 0 \\ -3{v}_{i1} & +(1-{\lambda}_{i}){v}_{i2} & -{v}_{i3} & = & 0 \\ -3{v}_{i1} & -{v}_{i2} & +(1-{\lambda}_{i}){v}_{i3} & = & 0 \end{array}$$

Das Gleichungssystem wird keine eindeutige Lösung haben, weil seine Determinante Null ist. Sie erhalten für die Eigenwerte:

Für ${\lambda}_{1}=-6$:

$$\begin{array}{llrcl} 3{v}_{11} & -3{v}_{12} & -3{v}_{13} & = & 0 \\ -3{v}_{11} & +7{v}_{12} & -{v}_{13} & = & 0 \\ -3{v}_{11} & -{v}_{12} & +7{v}_{13} & = & 0 \end{array}\,\begin{array}{l} (\text{I}) \\ (\text{II}) \\ (\text{III}) \end{array}$$

Die erste Gleichung kann eliminiert werden mit 2(I)+(II)+(III).

Aus (II)-(III) folgt:

$$8{v}_{12}-8{v}_{13}=0\Rightarrow\,{v}_{12}={v}_{13}$$

Damit folgt aus (II):

$$-3{v}_{11}+6{v}_{12}=0\Rightarrow\,{v}_{11}=2{v}_{12}$$

Wir wählen ${v}_{13}=1$ und erhalten ${v}_{12}=1$ und ${v}_{11}=2$.

Ein EV zu ${\lambda}_{1}$ ist damit $\vec{v}_{1}=\begin{pmatrix} 2 \\ 1 \\ 1 \end{pmatrix}$.

Für ${\lambda}_{2}=2$:

$$\begin{array}{llrcl} -5{v}_{21} & -3{v}_{22} & -3{v}_{23} & = & 0 \\ -3{v}_{21} & -{v}_{22} & -{v}_{23} & = & 0 \\ -3{v}_{21} & -{v}_{22} & -{v}_{23} & = & 0 \end{array}\begin{array}{l} (\text{I}) \\ (\text{II}) \\ (\text{III}) \end{array}$$

Gleichungen (II) und (III) sind identisch. Wir verwenden also nur (I) und (II).

Aus (I)-3(II) folgt direkt: $4{v}_{21}=0\Rightarrow\,{v}_{21}=0$

Damit folgt aus (II):

$$-{v}_{22}-{v}_{23}=0\Rightarrow\,{v}_{22}=-{v}_{23}$$

Wir wählen ${v}_{22}=1$ und erhalten ${v}_{23}=-1$ und ${v}_{21}=0$.

Ein EV zu ${\lambda}_{2}$ ist damit $\vec{v}_{2}=\begin{pmatrix} 0 \\ 1 \\ -1 \end{pmatrix}$.

Für ${\lambda}_{3}=3$:

$$\begin{array}{llrcl} -6{v}_{31} & -3{v}_{32} & -3{v}_{33} & = & 0 \\ -3{v}_{31} & -2{v}_{32} & -{v}_{33} & = & 0 \\ -3{v}_{31} & -{v}_{32} & -2{v}_{33} & = & 0 \end{array}\,\begin{array}{l} (\text{I}) \\ (\text{II}) \\ (\text{III}) \end{array}$$

Die erste Gleichung kann eliminiert werden mit (I)-(II)-(III).

Wir verwenden also nur (II) und (III).

Aus (II)-(III) folgt direkt: $-{v}_{32}+{v}_{33}=0\Rightarrow\,{v}_{32}={v}_{33}$

Damit folgt aus (II):

$$-3{v}_{31}-3{v}_{32}=0\Rightarrow\,{v}_{31}=-{v}_{32}$$

Wir wählen ${v}_{33}=1$ und erhalten ${v}_{32}=1$ und ${v}_{31}=-1$.

Ein EV zu ${\lambda}_{3}$ ist damit $\vec{v}_{3}=\begin{pmatrix} -1 \\ 1 \\ 1 \end{pmatrix}$.
```
````

```{admonition} Übung 7.5
:class: miniexercise, vernetzend
Gegeben seien die Matrix

$$\mathbf{A}=\begin{pmatrix} 1 & 2 & 0 \\ 2 & 1 & 0 \\ 0 & 0 & 4 \end{pmatrix}$$

sowie die Vektoren

$$\vec{w}_{1}=\begin{pmatrix} 1 \\ 1 \\ 0 \end{pmatrix}\qquad\text{und}\qquad\vec{w}_{2}=\begin{pmatrix} 1 \\ -1 \\ 0 \end{pmatrix}.$$

**a)** Bestimmen Sie die Determinante der Matrix $\mathbf{A}$. Untersuchen Sie, ob die Matrix $\mathbf{A}$ invertierbar ist.

**b)** Zeigen Sie, dass die Vektoren $\vec{w}_{1}$ und $\vec{w}_{2}$ Eigenvektoren von $\mathbf{A}$ sind. Bestimmen Sie die zugehörigen Eigenwerte.

**c)** Überprüfen Sie, ob die Eigenvektoren $\vec{w}_{1}$ und $\vec{w}_{2}$ orthogonal zueinander sind.

**d)** Bestimmen Sie einen Eigenvektor zum dritten Eigenwert.
```

`````{admonition} Lösung
:class: miniexercise, toggle

**a)** $\det(\mathbf{A})=-12\neq 0$, also ist $\mathbf{A}$ invertierbar.

**b)** $\mathbf{A}\vec{w}_{1}=3\,\vec{w}_{1}$ und $\mathbf{A}\vec{w}_{2}=-1\cdot\vec{w}_{2}$. Die Eigenwerte sind $\lambda_{1}=3$ und $\lambda_{2}=-1$.

**c)** Ja, denn $\vec{w}_{1}\cdot\vec{w}_{2}=0$.

**d)** Der dritte Eigenwert ist $\lambda_{3}=4$, ein zugehöriger Eigenvektor ist $\vec{w}_{3}=\begin{pmatrix} 0 \\ 0 \\ 1 \end{pmatrix}$.

````{dropdown} Lösungsweg a)
Wir berechnen die Determinante mit der Regel von Sarrus. Dazu schreiben wir die ersten beiden Spalten noch einmal rechts neben die Matrix:

$$\begin{matrix} 1 & 2 & 0 & 1 & 2 \\ 2 & 1 & 0 & 2 & 1 \\ 0 & 0 & 4 & 0 & 0 \end{matrix}$$

Die Produkte entlang der drei Hauptdiagonalen (von links oben nach rechts unten) werden addiert, die Produkte entlang der drei Nebendiagonalen (von links unten nach rechts oben) werden abgezogen:

$$\det(\mathbf{A})=1\cdot1\cdot4+2\cdot0\cdot0+0\cdot2\cdot0-0\cdot1\cdot0-0\cdot0\cdot1-4\cdot2\cdot2=4+0+0-0-0-16=-12$$

Eine quadratische Matrix ist genau dann invertierbar, wenn ihre Determinante ungleich null ist. Wegen $\det(\mathbf{A})=-12\neq 0$ ist $\mathbf{A}$ invertierbar.

```{admonition} Merke
:class: note
Ob die Determinante positiv oder negativ ist, spielt für die Invertierbarkeit keine Rolle. Entscheidend ist nur, ob sie null ist.
```
````

````{dropdown} Lösungsweg b)
Ein Vektor $\vec{w}\neq\vec{0}$ ist Eigenvektor von $\mathbf{A}$, wenn $\mathbf{A}\vec{w}$ ein Vielfaches von $\vec{w}$ ist: $\mathbf{A}\vec{w}=\lambda\vec{w}$. Der Faktor $\lambda$ ist dann der zugehörige Eigenwert. Man muss also nur das Produkt ausrechnen und vergleichen:

$$\mathbf{A}\vec{w}_{1}=\begin{pmatrix} 1 & 2 & 0 \\ 2 & 1 & 0 \\ 0 & 0 & 4 \end{pmatrix}\begin{pmatrix} 1 \\ 1 \\ 0 \end{pmatrix}=\begin{pmatrix} 1\cdot1+2\cdot1+0\cdot0 \\ 2\cdot1+1\cdot1+0\cdot0 \\ 0\cdot1+0\cdot1+4\cdot0 \end{pmatrix}=\begin{pmatrix} 3 \\ 3 \\ 0 \end{pmatrix}=3\cdot\begin{pmatrix} 1 \\ 1 \\ 0 \end{pmatrix}=3\,\vec{w}_{1}$$

Also ist $\vec{w}_{1}$ Eigenvektor zum Eigenwert $\lambda_{1}=3$.

$$\mathbf{A}\vec{w}_{2}=\begin{pmatrix} 1 & 2 & 0 \\ 2 & 1 & 0 \\ 0 & 0 & 4 \end{pmatrix}\begin{pmatrix} 1 \\ -1 \\ 0 \end{pmatrix}=\begin{pmatrix} 1-2 \\ 2-1 \\ 0 \end{pmatrix}=\begin{pmatrix} -1 \\ 1 \\ 0 \end{pmatrix}=-1\cdot\begin{pmatrix} 1 \\ -1 \\ 0 \end{pmatrix}=-1\cdot\vec{w}_{2}$$

Also ist $\vec{w}_{2}$ Eigenvektor zum Eigenwert $\lambda_{2}=-1$.
````

````{dropdown} Lösungsweg c)
Zwei Vektoren sind orthogonal, wenn ihr Skalarprodukt null ist:

$$\vec{w}_{1}\cdot\vec{w}_{2}=\begin{pmatrix} 1 \\ 1 \\ 0 \end{pmatrix}\cdot\begin{pmatrix} 1 \\ -1 \\ 0 \end{pmatrix}=1\cdot1+1\cdot(-1)+0\cdot0=0$$

Die beiden Eigenvektoren sind also orthogonal.

Das ist kein Zufall: $\mathbf{A}$ ist symmetrisch ($\mathbf{A}^{T}=\mathbf{A}$). Bei symmetrischen Matrizen stehen Eigenvektoren zu verschiedenen Eigenwerten immer senkrecht aufeinander.
````

````{dropdown} Lösungsweg d)
**Weg 1: Über das charakteristische Polynom.** Die Eigenwerte sind die Nullstellen von $\det(\mathbf{A}-\lambda\mathbf{E})$. Wir berechnen sie wie in a) mit der Regel von Sarrus:

$$
\begin{aligned}
\det(\mathbf{A}-\lambda\mathbf{E})&=\begin{vmatrix} 1-\lambda & 2 & 0 \\ 2 & 1-\lambda & 0 \\ 0 & 0 & 4-\lambda \end{vmatrix} \\
&=(1-\lambda)\cdot(1-\lambda)\cdot(4-\lambda)+2\cdot0\cdot0+0\cdot2\cdot0 \\
&\quad-0\cdot(1-\lambda)\cdot0-0\cdot0\cdot(1-\lambda)-(4-\lambda)\cdot2\cdot2 \\
&=(1-\lambda)^{2}\cdot(4-\lambda)-4\cdot(4-\lambda) \\
&=(4-\lambda)\cdot\left[ (1-\lambda)^{2}-4 \right]
\end{aligned}
$$

Im letzten Schritt haben wir den gemeinsamen Faktor $(4-\lambda)$ ausgeklammert.

Die eckige Klammer müssen wir gar nicht weiter ausrechnen: Für $\lambda=4$ ist der erste Faktor $4-\lambda=0$, also ist die ganze Determinante null. Damit ist $\lambda=4$ ein Eigenwert. Setzt man den quadratischen Term in der eckigen Klammer null, erhält man die beiden Eigenwerte $3$ und $-1$, die wir schon aus b) kennen. Der dritte Eigenwert ist also $\lambda_{3}=4$.

Den Eigenvektor erhält man aus $(\mathbf{A}-4\mathbf{E})\vec{v}=\vec{0}$:

$$\begin{pmatrix} -3 & 2 & 0 \\ 2 & -3 & 0 \\ 0 & 0 & 0 \end{pmatrix}\begin{pmatrix} x \\ y \\ z \end{pmatrix}=\begin{pmatrix} 0 \\ 0 \\ 0 \end{pmatrix}\qquad\Leftrightarrow\qquad\begin{array}{lrcll} & -3x+2y & = & 0 & \text{ (I)} \\ & 2x-3y & = & 0 & \text{ (II)} \\ & 0 & = & 0 & \text{ (III)} \end{array}$$

Aus (I) folgt $y=\frac{3}{2}x$. Eingesetzt in (II): $2x-\frac{9}{2}x=-\frac{5}{2}x=0$, also $x=0$ und damit $y=0$. Für $z$ gibt es keine Bedingung, $z$ ist frei wählbar. Wir setzen $z=t$ mit einem Parameter $t$ und erhalten

$$\vec{w}_{3}=\begin{pmatrix} 0 \\ 0 \\ t \end{pmatrix}.$$

Einen einzelnen Eigenvektor erhält man durch eine Wahl von $t$. Zum Beispiel für $t=1$ erhält man

$$\vec{w}_{3}=\begin{pmatrix} 0 \\ 0 \\ 1 \end{pmatrix}.$$

**Probe:** $\mathbf{A}\vec{w}_{3}=\begin{pmatrix} 0 \\ 0 \\ 4 \end{pmatrix}=4\,\vec{w}_{3}$. ✓

**Weg 2: Über das Kreuzprodukt.** Da $\mathbf{A}$ symmetrisch ist, steht der dritte Eigenvektor senkrecht auf $\vec{w}_{1}$ und $\vec{w}_{2}$ (siehe c). Einen solchen Vektor liefert das Kreuzprodukt:

$$\vec{w}_{1}\times\vec{w}_{2}=\begin{pmatrix} 1 \\ 1 \\ 0 \end{pmatrix}\times\begin{pmatrix} 1 \\ -1 \\ 0 \end{pmatrix}=\begin{pmatrix} 1\cdot0-0\cdot(-1) \\ 0\cdot1-1\cdot0 \\ 1\cdot(-1)-1\cdot1 \end{pmatrix}=\begin{pmatrix} 0 \\ 0 \\ -2 \end{pmatrix}$$

Das ist ein Vielfaches von $\vec{w}_{3}$ und damit ebenfalls ein Eigenvektor zu $\lambda_{3}=4$.
````
`````
