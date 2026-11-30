# 7.5 Eigenwerte und Eigenvektoren von (2×2)-Matrizen

Eigenwerte und Eigenvektoren bieten eine Möglichkeit, schwingende Systeme zu
analysieren. In diesem Kapitel werden die Grundlagen von Eigenwerten und
Eigenvektoren für $(2\times 2)$-Matrizen erklärt.

## Lernziele

```{admonition} Lernziele
:class: goals
* Sie kennen die Definition des Fachbegriffes **Eigenwert** und wissen, was ein
  **Eigenvektor** ist.
* Sie können die Eigenwerte und Eigenvektoren einer $(2\times 2)$-Matrix
  berechnen.
```

## Was sind Eigenwerte und Eigenvektoren?

Gegeben sei eine quadratische Matrix $\mathbf{A} \in \mathbb{R}^{2 \times 2}$.
Ein Vektor $\vec{v} \neq \vec{0} $ heißt **Eigenvektor** von $\mathbf{A}$, wenn
für einen Skalar $\lambda \in \mathbb{R}$ die folgende Gleichung gilt:

$$\mathbf{A} \vec{v} = \lambda \vec{v}.$$

Der Skalar $\lambda$ wird dabei als **Eigenwert** von $\mathbf{A}$ bezeichnet.
Dies bedeutet, dass die Wirkung der Matrix $\mathbf{A}$ auf den Vektor $\vec{v}$
lediglich eine Streckung oder Stauchung des Vektors um den Faktor $\lambda$
darstellt, ohne dessen Richtung zu verändern.

````{dropdown} Geometrische Bedeutung
:class-container: ohne-formelnummern

Eine Matrix $\mathbf{A}$ können wir als Abbildung auffassen: Sie macht aus jedem
Vektor $\vec{x}$ einen neuen Vektor $\mathbf{A}\vec{x}$. Für die meisten Vektoren
ändert sich dabei nicht nur die Länge, sondern auch die Richtung.
Eigenvektoren sind die Ausnahme: Sie bleiben auf ihrer Ursprungsgeraden und
werden nur um den Faktor $\lambda$ gestreckt oder gestaucht.

Wir sehen uns das an der Matrix

$$\mathbf{A} = \begin{pmatrix} 6 & 2 \\ 2 & 3 \end{pmatrix}$$

an, deren Eigenwerte und Eigenvektoren wir weiter unten ausrechnen. Für den
Einheitsvektor $\vec{u}$ in Richtung der $1$-Achse gilt

$$\mathbf{A}\vec{u} = \begin{pmatrix} 6 & 2 \\ 2 & 3 \end{pmatrix}\cdot\begin{pmatrix} 1 \\ 0 \end{pmatrix} = \begin{pmatrix} 6 \\ 2 \end{pmatrix}.$$

Der Vektor $\mathbf{A}\vec{u}$ hat also nicht nur eine andere Länge als
$\vec{u}$, er zeigt auch in eine andere Richtung als $\vec{u}$. Die Matrix
$\mathbf{A}$ hat den Vektor $\vec{u}$ also gestreckt *und* gedreht. Für
die Vektoren

$$\vec{v}_1 = \begin{pmatrix} 2 \\ 1 \end{pmatrix} \qquad\text{und}\qquad \vec{v}_2 = \begin{pmatrix} 1 \\ -2 \end{pmatrix}$$

erhalten wir dagegen

$$\mathbf{A}\vec{v}_1 = \begin{pmatrix} 14 \\ 7 \end{pmatrix} = 7\cdot\vec{v}_1 \qquad\text{und}\qquad \mathbf{A}\vec{v}_2 = \begin{pmatrix} 2 \\ -4 \end{pmatrix} = 2\cdot\vec{v}_2.$$

Die Matrix streckt $\vec{v}_1$ um den Faktor $7$ und $\vec{v}_2$ um den Faktor
$2$, ohne ihre Richtung zu ändern ({numref}`Abb. %s <eigenvektoren_geometrie>`).
$\vec{v}_1$ ist also ein Eigenvektor zum Eigenwert $\lambda_1 = 7$ und
$\vec{v}_2$ ein Eigenvektor zum Eigenwert $\lambda_2 = 2$.

```{figure} pics/eigenvektoren_geometrie.svg
---
width: 480px
name: eigenvektoren_geometrie
---
Die Matrix $\mathbf{A}$ dreht den Vektor $\vec{u}$ aus seiner Richtung heraus, die Eigenvektoren $\vec{v}_1$ und $\vec{v}_2$ bleiben auf ihren Geraden und werden nur gestreckt
(Quelle: eigene Darstellung; Lizenz: [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0))
```

Der Eigenwert gibt an, was mit einem Eigenvektor passiert:

* Bei $\lambda > 1$ wird er gestreckt, bei $0 < \lambda < 1$ gestaucht.
* Bei $\lambda < 0$ wird er zusätzlich umgeklappt und zeigt in die Gegenrichtung.
* Bei $\lambda = 0$ wird er auf den Nullvektor abgebildet. Die Matrix drückt
  dann eine ganze Richtung platt, und ihre Spalten spannen ein plattes
  Parallelogramm auf. Nach Abschnitt 7.1 ist dann $\det(\mathbf{A}) = 0$.

Ein anschauliches Beispiel liefern Drehungen im Raum. Eine
$(3\times 3)$-Rotationsmatrix dreht alle Vektoren, bis auf die Vektoren in
Richtung der Drehachse. Diese bleiben, wo sie sind. Vektoren in Richtung der
Drehachse sind daher Eigenvektoren der Rotationsmatrix. Der zugehörige
Eigenwert ist $1$, denn eine Drehung ändert die Länge eines Vektors nicht und
klappt die Drehachse auch nicht um. Für die Drehung um die $3$-Achse aus
Übung 7.3 gilt zum Beispiel

$$\begin{pmatrix} \cos\varphi & -\sin\varphi & 0 \\ \sin\varphi & \cos\varphi & 0 \\ 0 & 0 & 1 \end{pmatrix}\cdot\begin{pmatrix} 0 \\ 0 \\ 1 \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \\ 1 \end{pmatrix} = 1\cdot\begin{pmatrix} 0 \\ 0 \\ 1 \end{pmatrix}.$$

Auch in der Mechanik haben Eigenvektoren eine anschauliche Bedeutung. Der
Spannungszustand in einem belasteten Bauteil wird durch den
**Spannungstensor** beschrieben, eine symmetrische Matrix. Im ebenen Fall hat
er die Form

$$\boldsymbol{\sigma} = \begin{pmatrix} \sigma_x & \tau_{xy} \\ \tau_{xy} & \sigma_y \end{pmatrix}.$$

Schneidet man das Bauteil gedanklich an einer Stelle auf, und ist $\vec{n}$ der
Normaleneinheitsvektor der Schnittfläche, dann gibt
$\boldsymbol{\sigma}\cdot\vec{n}$ die Spannung an, die auf diese Schnittfläche
wirkt. Im Allgemeinen hat sie einen Anteil senkrecht zur Schnittfläche
(Normalspannung) und einen Anteil in der Schnittfläche (Schubspannung). Ist
$\vec{n}$ aber ein Eigenvektor von $\boldsymbol{\sigma}$, dann gilt
$\boldsymbol{\sigma}\cdot\vec{n} = \lambda\cdot\vec{n}$: Die Spannung steht
senkrecht auf der Schnittfläche, und es gibt keine Schubspannung. Die
Eigenvektoren heißen deshalb **Hauptspannungsrichtungen**, die Eigenwerte
**Hauptspannungen**. Die Hauptspannungen sind die größte und die kleinste
Normalspannung, die an dieser Stelle auftreten. Mit ihnen wird zum Beispiel
geprüft, ob ein Bauteil der Belastung standhält.

Fassen wir die Matrix $\mathbf{A}$ von oben als ebenen Spannungszustand mit
$\sigma_x = 6\,\mathrm{MPa}$, $\sigma_y = 3\,\mathrm{MPa}$ und
$\tau_{xy} = 2\,\mathrm{MPa}$ auf, dann sind die Hauptspannungen
$7\,\mathrm{MPa}$ und $2\,\mathrm{MPa}$. Sie wirken in den Richtungen
$\vec{v}_1$ und $\vec{v}_2$. Diese beiden Richtungen stehen senkrecht
aufeinander, denn $\vec{v}_1\cdot\vec{v}_2 = 2\cdot 1 + 1\cdot(-2) = 0$. Das ist
kein Zufall: Bei symmetrischen Matrizen stehen Eigenvektoren zu verschiedenen
Eigenwerten immer senkrecht aufeinander.
````

## Wie werden Eigenwerte berechnet?

Um die Eigenwerte $\lambda$ einer $(2\times 2)$-Matrix $\mathbf{A}$ zu berechnen,
muss die **charakteristische Gleichung** gelöst werden. Diese ergibt sich aus
der Determinante der Matrix $\mathbf{A} - \lambda \mathbf{E} $, wobei
$\mathbf{E}$ die Einheitsmatrix ist. Die charakteristische Gleichung lautet:

```{math}
:label: chap07sec05_charakteristische_gleichung
\det(\mathbf{A} - \lambda \mathbf{E}) = 0.
```

Für eine Matrix $\mathbf{A} = \begin{pmatrix} a & b \\ c & d \end{pmatrix}$
ergibt sich die charakteristische Gleichung zu:

$$ \det\begin{pmatrix} a - \lambda & b \\ c & d - \lambda \end{pmatrix} = (a -
\lambda)(d - \lambda) - bc = 0. $$

Dies ist eine quadratische Gleichung für $\lambda$, deren Lösungen die
Eigenwerte der Matrix $\mathbf{A}$ sind.

Wir betrachten als Beispiel die $(2\times 2)$-Matrix

$$
\mathbf{A} = \begin{pmatrix} 6 & 2 \\ 2 & 3 \end{pmatrix}.
$$

Zunächst berechnen wir die Eigenwerte $\lambda$ der Matrix $\mathbf{A}$. Dazu
lösen wir die charakteristische Gleichung:

$$
\det(\mathbf{A} - \lambda \mathbf{E}) = 0.
$$

Die Matrix $\mathbf{A} - \lambda \mathbf{E}$ ergibt sich zu

$$
\mathbf{A} - \lambda \mathbf{E} =
\begin{pmatrix} 6 - \lambda & 2 \\ 2 & 3 - \lambda \end{pmatrix}.
$$

Nun berechnen wir die Determinante dieser Matrix:

$$
\det\begin{pmatrix} 6 - \lambda & 2 \\ 2 & 3 - \lambda \end{pmatrix}
= (6 - \lambda)(3 - \lambda) - 2 \cdot 2.
$$

Damit ergibt die charakteristische Gleichung

$$
(6 - \lambda)(3 - \lambda) - 4 =
18 - 9\lambda + \lambda^2 - 4 = \lambda^2 - 9\lambda + 14 = 0.
$$

Diese quadratische Gleichung lösen wir mit der pq-Formel:

$$\begin{aligned}
\lambda_{1/2}
&= \frac{-(-9)}{2} \pm \sqrt{\frac{81}{4} - 14} \\
&= \frac{9}{2} \pm \sqrt{\frac{81-56}{4}} \\
&= \frac{9}{2} \pm \frac{5}{2}.
\end{aligned}$$

Damit erhalten wir die beiden Eigenwerte

$$
\lambda_{1} = \frac{9}{2} + \frac{5}{2} = 7 \; \text{ und } \;
\lambda_{2} = \frac{9}{2} - \frac{5}{2} = 2.
$$

## Wie werden die Eigenvektoren berechnet?

Ist ein Eigenwert $\lambda$ gefunden, so lassen sich die zugehörigen
Eigenvektoren $\vec{v}$ berechnen, indem das Gleichungssystem

$$
(\mathbf{A} - \lambda \mathbf{E}) \vec{v} = \vec{0}
$$

gelöst wird. Dies führt auf ein lineares Gleichungssystem, dessen Lösungen die
Eigenvektoren der Matrix $\mathbf{A}$ sind.

Wir demonstrieren die Vorgehensweise an dem obige Beispiel. Mithilfe der
charakteristischen Gleichung {eq}`chap07sec05_charakteristische_gleichung` haben wir bereits zu der Matrix

$$\mathbf{A} = \begin{pmatrix} 6 & 2 \\ 2 & 3 \end{pmatrix}.$$

die beiden Eigenwerte $\lambda_1 = 7$ und $\lambda_2 = 2$ gefunden. Zu jedem
dieser beiden Eigenwerte wird nun der dazugehörige Eigenvektor berechnet.

### Eigenvektor zu $\lambda_1 = 7$:

Das Gleichungssystem lautet:

$$
(\mathbf{A} - 7 \mathbf{E}) \vec{v}_{1} = \vec{0}.
$$

Die Matrix $\mathbf{A} - 7 \mathbf{E}$ ist:

$$
\mathbf{A} - 7 \mathbf{E} =
\begin{pmatrix} 6 - 7 & 2 \\ 2 & 3 - 7 \end{pmatrix} =
\begin{pmatrix} -1 & 2 \\ 2 & -4 \end{pmatrix}.
$$

Somit müssen wir das lineare Gleichungssystem

$$
\begin{pmatrix} -1 & 2 \\ 2 & -4 \end{pmatrix} \cdot
\begin{pmatrix} x \\ y \end{pmatrix} =
\begin{pmatrix} 0 \\ 0 \end{pmatrix}
$$

lösen. Dies ergibt zwei Gleichungen:

$$\begin{aligned}
-1 x + 2 y &= 0 \quad \text{(I)}\\
2 x - 4 y &= 0 \quad \text{(II)}
\end{aligned}$$

Gleichung (I) lösen wir nach $x$ auf:

$$x = 2 y.$$

Setzen wir dies in Gleichung (II) ein:

$$
2 (2 y) - 4 y = 0 \quad \Rightarrow \quad 4 y - 4 y = 0.
$$

Dies ist immer erfüllt, wir haben unendlich viele Lösungen. Daher wählen wir
einen Parameter $s$ für $y$, also

$$y = s,$$

was $x = 2s$ ergibt. Die Menge aller Eigenvektoren zu $\lambda_1 = 7$ ist also

$$
\vec{v}_1 = s\cdot\begin{pmatrix} 2 \\ 1 \end{pmatrix}.
$$

### Eigenvektor zu $\lambda_2 = 2$:

Das Gleichungssystem lautet:

$$(\mathbf{A} - 2 \mathbf{E}) \vec{v}_{2} = \vec{0}.$$

Die Matrix $\mathbf{A} - 2 \mathbf{E}$ ist:

$$
\mathbf{A} - 2 \mathbf{E} =
\begin{pmatrix} 6 - 2 & 2 \\ 2 & 3 - 2 \end{pmatrix} =
\begin{pmatrix} 4 & 2 \\ 2 & 1 \end{pmatrix}.
$$

Das lineare Gleichungssystem lautet

$$
\begin{pmatrix} 4 & 2 \\ 2 & 1 \end{pmatrix} \cdot
\begin{pmatrix} x \\ y \end{pmatrix} = \begin{pmatrix} 0 \\ 0 \end{pmatrix}.
$$

Dies ergibt zwei Gleichungen:

$$\begin{aligned}
4 x + 2 y &= 0 \quad \text{(I)}\\
2 x + 1 y &= 0 \quad \text{(II)}
\end{aligned}$$

Gleichung (II) lösen wir nach $y$ auf:

$$y = -2 x.$$

Setzen wir dies in Gleichung (I) ein:

$$
4 x + 2 (-2 x) = 0 \quad \Rightarrow \quad 4 x - 4 x = 0.
$$

Dies ist immer erfüllt, daher wählen wir $x = t$, was $y = -2 t$ ergibt.

Der Eigenvektor zu $\lambda_2 = 2$ ist also

$$
\vec{v}_2 = t\cdot\begin{pmatrix} 1 \\ -2 \end{pmatrix}.
$$

In dem folgenden Video wird ein weiteres Beispiel gerechnet.

```{dropdown} Video "Eigenwerte, Eigenvektoren 2x2" von Daniel Jung
<iframe width="560" height="315" src="https://www.youtube.com/embed/Rr0aa7oo5u8"
title="YouTube video player" frameborder="0" allow="accelerometer; autoplay;
clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe>
```

## Zusammenfassung und Ausblick

In diesem Kapitel haben wir gelernt, was Eigenwerte und Eigenvektoren sind.
Diese Definition ist auch für größere quadratische Matrizen gültig, nur die
Berechnung wird etwas länglicher. Das sehen wir uns im nächsten Kapitel an.
