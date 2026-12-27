# Emu Exclusion Fence: Impact Analysis

In 1932, Australia sent soldiers with machine guns to keep emus off its farmland. The emus won. This project looks at the alternative: a fence that stops an emu without injuring it.

**Status:** in progress. The impact requirement is done. Wire, post spacing, and CAD are next.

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

## Result

![Peak force vs. max stretch](figures/fig1_peak_force_vs_stretch.png)

*Figure 1. Peak force on a 40 kg emu hitting the fence at 13.4 m/s, modeled as a linear spring. Staying under an assumed 10 g limit takes at least 1.84 m of stretch.*

| Max stretch | Peak force | Deceleration |
|---|---|---|
| 0.5 m | 14,400 N | ~37 g |
| 1 m | 7,200 N | ~18 g |
| 2 m | 3,600 N | ~9 g |
| 3 m | 2,400 N | ~6 g |

**Design requirement:** at least 1.84 m of stretch, with an effective stiffness of about 2,100 N/m or lower.

## Assumptions and limitations

- The emu hits the fence head-on at full speed. This is the worst case.
- The fence behaves as an ideal linear spring (Hooke's law). A real wire pushed sideways gets stiffer as it deflects, so its peak force would be higher than this model predicts.
- The 10 g limit is a placeholder, not a measured injury threshold.

## Next steps

- [ ] Wire strain vs. post spacing
- [ ] Compare three fence designs
- [ ] CAD model of one fence section
