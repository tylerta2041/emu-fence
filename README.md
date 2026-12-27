# Emu Exclusion Fence: Impact Analysis

In 1932, Australia sent soldiers with machine guns to keep emus off its farmland. The emus won. This project looks at the alternative: a fence that stops an emu without injuring it.

**Status:** in progress. The first pass (Results 1 to 3) used a linear spring. Result 4 shows that model was too optimistic, so Figures 2 and 3 are being redone with the corrected number.

## The problem

A rigid fence stops an emu over a very short distance, which means a very high force. A fence that gives spreads the same energy over a longer distance. So how far does it need to stretch?

## Impact model

| Input | Value |
|---|---|
| Emu mass | 40 kg |
| Impact speed | 13.4 m/s (30 mph) |
| Deceleration limit | 10 g (assumed) |

1. Kinetic energy: E = ½mv² ≈ 3,600 J
2. The fence absorbs all of it as a spring: ½kx² = 3,600
3. Peak force: F = kx
4. Combining the two, k cancels: **F = 7200 / x**

## Result 1: how far the fence must give

![Peak force vs. max stretch](figures/fig1_peak_force_vs_stretch.png)

*Figure 1. Peak force on a 40 kg emu hitting the fence at 13.4 m/s, modeled as a linear spring. Staying under an assumed 10 g limit takes at least 1.84 m of stretch.*

| Max stretch | Peak force | Deceleration |
|---|---|---|
| 0.5 m | 14,400 N | ~37 g |
| 1 m | 7,200 N | ~18 g |
| 2 m | 3,600 N | ~9 g |
| 3 m | 2,400 N | ~6 g |

**First-pass requirement:** at least 1.84 m of stretch, with an effective stiffness of about 2,100 N/m or lower. Result 4 corrects this.

## Result 2: how much the wire must stretch

The fence moves 1.84 m sideways, but the wire itself stretches much less. If the emu hits the middle of a span of length L and the posts don't move, the stretched length is 2√((L/2)² + 1.84²).

![Wire stretch vs. post spacing](figures/fig2_wire_stretch_vs_post_spacing.png)

*Figure 2. Wire stretch needed for 1.84 m of sideways movement at mid-span. With an assumed elastic limit of 0.5% for steel, posts must be at least about 37 m apart for the wire to spring back.*

| Post spacing | Wire stretch |
|---|---|
| 5 m | ~24% |
| 10 m | ~6.6% |
| 20 m | ~1.7% |
| 40 m | ~0.4% |

**Takeaway:** plain steel wire doesn't work at close post spacing. It needs either very long spans or something stretchier.

## Result 3: how hard the wire gets pulled

At full deflection the wire forms a wide, shallow V. Only a small part of its tension points back at the emu, so the tension is much larger than the impact force: T = F / (2 sin θ), where sin θ = 1.84 / √((L/2)² + 1.84²).

![Wire tension vs. post spacing](figures/fig3_wire_tension_vs_post_spacing.png)

*Figure 3. Wire tension at 1.84 m of deflection under the 3,920 N (10 g) load. The dashed line marks the minimum spacing for steel from Figure 2.*

| Post spacing | Wire tension |
|---|---|
| 5 m | ~3,300 N |
| 10 m | ~5,700 N |
| 20 m | ~10,800 N |
| 37 m | ~19,800 N |

**Takeaway:** close posts stretch the wire too much, and far posts pull it too hard. At the shortest spacing where steel springs back, the wire carries about five times the impact force. This is the total, so it would be shared if several wires take the hit.

## Result 4: correcting the model

Results 1 to 3 treat the fence as a linear spring. A straight wire with no pre-tension doesn't behave that way. It barely resists at first, then stiffens quickly, and for small angles its sideways force grows with the cube of deflection:

| Model | Force | Energy absorbed | Peak force |
|---|---|---|---|
| Linear spring | F = kx | ½kx² | 2E/x = 7200/x |
| Straight wire | F ≈ cx³ | ¼cx⁴ | 4E/x = 14400/x |

![Ideal spring vs. real wire](figures/fig4_spring_vs_real_wire.png)

*Figure 4. Peak force for an ideal spring and a straight wire absorbing the same 3,600 J. Staying under the assumed 10 g limit takes 3.67 m of deflection with the wire, not 1.84 m.*

**Takeaway:** for the same deflection, the wire doubles the peak force. **Corrected requirement: at least 3.67 m of deflection** for a fence made of straight, untensioned wire. Pre-tension or a stretchier material could bring this down.

## Assumptions and limitations

- The emu hits the fence head-on at full speed. This is the worst case.
- Results 1 to 3 assume an ideal linear spring (Hooke's law). Result 4 replaces it with a straight elastic wire, using a small-angle approximation.
- The 10 g limit is a placeholder, not a measured injury threshold.
- The 0.5% steel limit is a rough estimate. It depends on the wire and will be replaced with a datasheet value.
- The posts are rigid, and the wire starts straight with no pre-tension.

## Next steps

- [x] Wire stretch vs. post spacing
- [x] Wire tension at impact
- [x] Replace the linear spring with a real wire model
- [ ] Redo Figures 2 and 3 with 3.67 m of deflection
- [ ] Compare three fence designs
- [ ] CAD model of one fence section
