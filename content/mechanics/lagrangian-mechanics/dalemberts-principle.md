---
id: mechanics/lagrangian-mechanics/dalemberts-principle
title: "D'Alembert's principle"
summary: The statement that constraint forces do no virtual work, leading to equations of motion free of constraint forces.
prerequisites: [mechanics/lagrangian-mechanics/virtual-work-principle]
tags: [virtual-work, constraints, lagrange-equations]
aliases: ["principio di d'Alembert"]
status: ai-draft
generated_by: claude-sonnet-5-5
reviews: []
---

D'Alembert's principle replaces the unknown constraint forces by a statement about virtual work: for ideal constraints the forces that enforce them do no work in any virtual displacement. Combined with [generalized coordinates](generalized-coordinates.md) it produces one equation per degree of freedom with the constraint forces already gone.

## Virtual displacements

A **virtual displacement** $\delta\vec r_a$ is an infinitesimal change of the positions that is consistent with the constraints at a fixed instant of time ($\delta t=0$). It is not a real motion. For a bead on a hoop it is a small step along the hoop.

Split the force on particle $a$ into an applied part $\vec F_a$ and a constraint force $\vec f_a$. A constraint is **ideal** if $\sum_a \vec f_a\cdot\delta\vec r_a=0$ for every virtual displacement. Smooth surfaces, rigid rods and inextensible strings are ideal; sliding friction is not.

## The principle

Newton's second law for each particle is $\vec F_a+\vec f_a=m_a\ddot{\vec r}_a$. Multiplying by $\delta\vec r_a$, summing, and using the ideal condition gives **d'Alembert's principle**:

$$
\sum_a\left(\vec F_a-m_a\ddot{\vec r}_a\right)\cdot\delta\vec r_a=0 .
$$

The $\delta\vec r_a$ are not independent because of the constraints, but expressing them as $\delta\vec r_a=\sum_i(\partial\vec r_a/\partial q_i)\,\delta q_i$ in terms of independent $\delta q_i$ makes each coefficient vanish separately.

## Lagrange's equations

Using the identities $\partial\dot{\vec r}_a/\partial\dot q_i=\partial\vec r_a/\partial q_i$ and $\frac{\dd}{\dd t}(\partial\vec r_a/\partial q_i)=\partial\dot{\vec r}_a/\partial q_i$, one finds $\sum_a m_a\ddot{\vec r}_a\cdot\partial\vec r_a/\partial q_i=\frac{\dd}{\dd t}\frac{\partial T}{\partial\dot q_i}-\frac{\partial T}{\partial q_i}$, where $T$ is the kinetic energy. With the generalized force $Q_i$ the principle becomes

$$
\frac{\dd}{\dd t}\frac{\partial T}{\partial\dot q_i}-\frac{\partial T}{\partial q_i}=Q_i,\qquad i=1,\dots,n .
$$

If $Q_i=-\partial V/\partial q_i$ with $V$ independent of velocities, this is the Euler-Lagrange equation for $L=T-V$, which the [principle of least action](principle-of-least-action.md) derives from a different starting point.

## Worked example

In an Atwood machine, masses $m_1$ and $m_2$ hang on a light string over a frictionless pulley. The string length fixes $x_2=\ell-x_1$, so take $q=x_1$ (measured downward). Then $T=\tfrac12(m_1+m_2)\dot q^2$, $\partial T/\partial q=0$, and the applied force gives $Q=(m_1-m_2)g$. The equation of motion is

$$
(m_1+m_2)\ddot q=(m_1-m_2)g\quad\Rightarrow\quad \ddot q=\frac{m_1-m_2}{m_1+m_2}\,g .
$$

For $m_1=3\unit{kg}$, $m_2=1\unit{kg}$ and $g=9.81\unit{m/s^2}$: $\ddot q=\tfrac{2}{4}(9.81)=4.905\unit{m/s^2}$. The string tension never appeared.

**Limiting cases.** For $m_1=m_2$ the acceleration is zero; for $m_2\to0$ it tends to $g$, free fall.
