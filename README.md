# Emu Exclusion Fence: Impact Analysis

In 1932, Australia sent soldiers with machine guns to keep emus off its farmland. The emus won. This project looks at the alternative: a fence that stops an emu without injuring it.

**Status:** in progress. The impact and wire analysis is done. Material choice, design comparison, and CAD are next.

**Main finding so far:** a fence made of straight, untensioned wire has to give at least 3.67 m to stay under 10 g. Plain steel wire would need posts about 73 m apart to survive that, so it isn't practical.

## The problem

A rigid fence stops an emu over a very short distance, which means a very high force. A fence that gives spreads the same energy over a longer distance. So how far does it need to give?

## Inputs

| Input | Value |
|---|---|
| Emu mass, $m$ | 40 kg |
| Impact speed, $v$ | 13.4 m/s (30 mph) |
| Kinetic energy, $E = \frac{1}{2}mv^2$ | about 3,600 J |
| Deceleration limit | 10 g (assumed), or 3,920 N |

## Step 1: first pass with an ideal spring

The fence absorbs all the energy as a spring with stiffness $k$ and maximum stretch $x$:

```math
E = \frac{1}{2}kx^2 \quad\Rightarrow\quad k = \frac{2E}{x^2}
```

Substituting into Hooke's law, $k$ cancels:

```math
F_{\text{peak}} = kx = \frac{2E}{x} = \frac{7200}{x}
```

![Peak force vs. max stretch](figures/fig1_peak_force_vs_stretch.png)

*Figure 1. Peak force on a 40 kg emu hitting the fence at 13.4 m/s, modeled as a linear spring. Staying under an assumed 10 g limit takes at least 1.84 m of stretch.*

## Step 2: correcting the model

A straight wire with no pre-tension doesn't act like a linear spring. It barely resists at first, then stiffens quickly. For small angles, its sideways force grows with the cube of deflection.

| Model | Force | Energy absorbed | Peak force |
|---|---|---|---|
| Linear spring | $F = kx$ | $\frac{1}{2}kx^2$ | $\frac{2E}{x} = \frac{7200}{x}$ |
| Straight wire | $F \approx cx^3$ | $\frac{1}{4}cx^4$ | $\frac{4E}{x} = \frac{14400}{x}$ |

![Ideal spring vs. real wire](figures/fig2_spring_vs_real_wire.png)

*Figure 2. Peak force for an ideal spring and a straight wire absorbing the same 3,600 J. The wire needs 3.67 m of deflection to stay under 10 g, not 1.84 m.*

For the same deflection, the wire doubles the peak force. **The rest of the analysis uses the corrected 3.67 m.**

## Step 3: how much the wire stretches

The fence moves 3.67 m sideways, but the wire itself stretches much less. If the emu hits the middle of a span of length $L$, the wire deflects by $d = 3.67$ m, and the posts don't move, then:

```math
L_{\text{stretched}} = 2\sqrt{\left(\frac{L}{2}\right)^2 + d^2}
```

```math
\text{stretch (\%)} = 100 \cdot \frac{L_{\text{stretched}} - L}{L}
```

![Wire stretch vs. post spacing](figures/fig3_wire_stretch_vs_post_spacing.png)

*Figure 3. Wire stretch needed for 3.67 m of deflection at mid-span. With an assumed elastic limit of 0.5% for steel, posts must be about 73 m apart for the wire to spring back.*

## Step 4: how hard the wire gets pulled

At full deflection the wire forms a wide, shallow V. Only a small part of its tension points back at the emu, so the tension is much larger than the impact force. With $\theta$ as the angle between the wire and its original line:

```math
T = \frac{F}{2\sin\theta}, \qquad \sin\theta = \frac{d}{\sqrt{\left(\frac{L}{2}\right)^2 + d^2}}
```

![Wire tension vs. post spacing](figures/fig4_wire_tension_vs_post_spacing.png)

*Figure 4. Wire tension at 3.67 m of deflection under the 3,920 N (10 g) load. The dashed line marks the minimum spacing for steel from Figure 3.*

| Post spacing | Wire stretch | Wire tension |
|---|---|---|
| 10 m | ~24% | ~3,300 N |
| 20 m | ~6.5% | ~5,700 N |
| 40 m | ~1.7% | ~10,900 N |
| 73 m | ~0.5% | ~19,700 N |

**Takeaway:** close posts stretch the wire too much, and far posts pull it too hard. At the shortest spacing where steel springs back, the wire carries about five times the impact force. This is the total, so it would be shared if several wires take the hit. A stretchier material or pre-tension is the likely way out.

## Assumptions and limitations

- The emu hits the fence head-on, at mid-span, at full speed. This is the worst case for speed.
- The 10 g limit is a placeholder, not a measured injury threshold.
- The 0.5% steel limit is a rough estimate. It depends on the wire and will be replaced with a datasheet value.
- The posts are rigid, and the wire starts straight with no pre-tension.
- The cubic wire model is a small-angle approximation, so it's less accurate at close post spacing.

## Next steps

- [x] Impact force vs. stretch
- [x] Replace the ideal spring with a wire model
- [x] Wire stretch and tension vs. post spacing
- [ ] Choose a stretchier material
- [ ] Compare three fence designs
- [ ] CAD model of one fence section
