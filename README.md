# Emu Exclusion Fence: Impact Analysis

In 1932, Australia sent soldiers with machine guns to keep emus off its farmland. The emus won. This project looks at the better alternative: a fence that stops an emu without injuring it.

**Status:** in progress. The impact analysis, damping, and a CAD model of one section are done on paper. Rebound, contact injury, and a sourced injury limit are still open. The fence is a paper design and hasn't been built. The one thing tested so far is the friction clamp, dry, in a small home test (Step 11).

**Main finding so far:** a fence made of straight, untensioned wire has to give at least 3.67 m to stay under 10 g. Plain steel wire would need posts about 73 m apart to survive that, so it isn't practical. Steel wire with garage door springs and friction clamps at the posts works on paper at 10 m spacing. The final layout peaks at about 8 to 10 g for emus from about 35 to 60 kg, but still throws them back at up to about 21 mph.

![CAD model of one fence section](figures/fig6_fence_section.png)

## The problem

A rigid fence stops an emu over a short distance, which results in a high force. A fence that gives spreads the same energy over a longer distance, reducing force. So how far does it need to give?

## Inputs

| Input | Value |
|---|---|
| Emu mass, $m$ | 40 kg |
| Impact speed, $v$ | 13.4 m/s ([30 mph](https://denverzoo.org/wp-content/uploads/2018/09/Emu.pdf)) |
| Kinetic energy, $E = \frac{1}{2}mv^2$ | about 3,600 J |
| Deceleration limit | 10 g (assumed), or 3,920 N |

## Step 1: First pass with an ideal spring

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

## Step 2: Correcting the model

A straight wire with no pre-tension doesn't act like a linear spring. It barely resists at first, then stiffens quickly. For small angles, its sideways force grows with the cube of deflection.

| Model | Force | Energy absorbed | Peak force |
|---|---|---|---|
| Linear spring | $F = kx$ | $\frac{1}{2}kx^2$ | $2E/x = 7200/x$ |
| Straight wire | $F \approx cx^3$ | $\frac{1}{4}cx^4$ | $4E/x = 14400/x$ |

![Ideal spring vs. real wire](figures/fig2_spring_vs_real_wire.png)

*Figure 2. Peak force for an ideal spring and a straight wire absorbing the same 3,600 J. The wire needs 3.67 m of deflection to stay under 10 g, not 1.84 m.*

For the same deflection, the wire doubles the peak force. **The rest of the analysis uses the corrected 3.67 m.**

## Step 3: How much the wire stretches

The fence moves 3.67 m sideways, but the wire itself stretches much less. If the emu hits the middle of a span of length $L$, the wire deflects by $d = 3.67$ m, and the posts don't move, then:

```math
L_{\text{stretched}} = 2\sqrt{(L/2)^2 + d^2}
```

```math
\text{stretch (\%)} = 100 \cdot \frac{L_{\text{stretched}} - L}{L}
```

![Wire stretch vs. post spacing](figures/fig3_wire_stretch_vs_post_spacing.png)

*Figure 3. Wire stretch needed for 3.67 m of deflection at mid-span. With an assumed elastic limit of 0.5% for steel, posts must be about 73 m apart for the wire to spring back.*

## Step 4: How hard the wire gets pulled

At full deflection the wire forms a wide, shallow V. Only a small part of its tension points back at the emu, so the tension is much larger than the impact force. With $\theta$ as the angle between the wire and its original line:

```math
T = \frac{F}{2\sin\theta}, \qquad \sin\theta = \frac{d}{\sqrt{(L/2)^2 + d^2}}
```

![Wire tension vs. post spacing](figures/fig4_wire_tension_vs_post_spacing.png)

*Figure 4. Wire tension at 3.67 m of deflection under the 3,920 N (10 g) load. The dashed line marks the minimum spacing for steel from Figure 3.*

| Post spacing | Wire stretch | Wire tension |
|---|---|---|
| 10 m | ~24% | ~3,300 N |
| 20 m | ~6.5% | ~5,700 N |
| 40 m | ~1.7% | ~10,900 N |
| 73 m | ~0.5% | ~19,700 N |

**Takeaway:** close posts stretch the wire too much, and far posts pull it too hard. At the shortest spacing where steel springs back, the wire carries about five times the impact force. This is the total, so it would be shared if several wires take the hit. That's why the final design adds springs at the ends.

## Step 5: Comparing three designs

At 10 m post spacing, the line has to get about 2.4 m longer. That stretch doesn't have to come from the whole line. A trampoline works the same way: the mat barely stretches, and the springs around the edge do the work.

| Design | Result |
|---|---|
| A. All steel wire | Needs posts about 73 m apart. Not practical. |
| B. All rubber line | Stretches easily, but is so soft it needs a line roughly 10 cm thick (rough estimate). Degrades in sunlight. |
| **C. Steel wire with a spring at each end** | **Works on paper at 10 m, using springs you can buy.** |

## Step 6: Checking Design C

**Spring:** garage door extension spring for an 8 ft door, 140 lb pull (size code 27x48-140). These springs are rated by their pull when stretched by [half the door height](https://shop.ddmgaragedoors.com/pages/garage-door-extension-springs-parts), here 48 in.

| | Value |
|---|---|
| Rated stretch | 48 in (1.22 m) |
| Pull at rated stretch | 140 lb (623 N) |
| Stiffness, $k$ | about 511 N/m |

With $n$ wires there are $2n$ springs. Setting their stored energy equal to the emu's gives the stretch $s$ of each spring:

```math
E = 2n \cdot \frac{1}{2}ks^2 \quad\Rightarrow\quad s = \sqrt{\frac{E}{nk}}
```

The deflection $d$ and peak force on the emu follow from the geometry:

```math
d = \sqrt{(L/2 + s)^2 - (L/2)^2}, \qquad F = 2nks \cdot \frac{d}{L/2 + s}
```

| Wires hit | Spring stretch (max 1.22 m) | Deflection | Peak deceleration | Works? |
|---|---|---|---|---|
| 4 | 1.33 m | 3.9 m | 8.5 g | No, springs overstretch |
| 5 | 1.19 m | 3.6 m | 9.1 g | Yes, barely |
| 6 | 1.08 m | 3.5 m | 9.7 g | Yes |
| 8 | 0.94 m | 3.2 m | 10.6 g | No, over 10 g |

**Takeaway:** the emu has to load 5 or 6 wires. With fewer, the springs overstretch. With more, the fence is too stiff. The margin is thin either way.

## Step 7: How much the assumptions matter

**Emu weight.** Sources disagree. The Denver Zoo lists [30 to 55 kg](https://denverzoo.org/wp-content/uploads/2018/09/Emu.pdf). The Smithsonian's National Zoo lists adult males at [50 to 55 kg, and females about 5 kg heavier](https://nationalzoo.si.edu/animals/emu). A 1964 study of 58 adult emus from Western Australia's northern wheatbelt found an [average of 79.4 lb](https://publish.csiro.au/mu/MU964214), or 36 kg. The 40 kg used in this analysis is slightly above that average, and 60 kg is a heavy bird.

| Wires hit | 40 kg: stretch | 40 kg: peak | 60 kg: stretch | 60 kg: peak | Works for both? |
|---|---|---|---|---|---|
| 5 | 1.19 m | 9.1 g | 1.45 m | 8.0 g | No, 60 kg overstretches |
| 6 | 1.08 m | 9.7 g | 1.33 m | 8.5 g | No, 60 kg overstretches |
| 7 | 1.00 m | 10.1 g | 1.23 m | 8.9 g | No, fails both |
| 8 | 0.94 m | 10.6 g | 1.15 m | 9.3 g | No, 40 kg over 10 g |
| 9 | 0.88 m | 10.9 g | 1.08 m | 9.7 g | No, 40 kg over 10 g |

**Takeaway:** no single wire count works for both weights.

**Deceleration limit.** The 10 g limit is assumed, so here is what a stricter one would do. For the straight wire model, mass cancels:

```math
x = \frac{4E}{F} = \frac{2v^2}{a}
```

| Assumed limit | Deflection needed |
|---|---|
| 10 g | 3.7 m |
| 7 g | 5.2 m |
| 5 g | 7.3 m |

Design C can't adapt to a stricter limit as is. With these springs at 10 m spacing, the lowest peak it can reach without overstretching is about 9 g.

## Step 8: Adding friction

Without damping, the springs throw the emu back at close to its impact speed. A friction clamp on each spring turns some of that energy into heat. With a constant friction force $f$ per spring, the energy balance becomes:

```math
E = 2n\left(\frac{1}{2}ks^2 + fs\right)
```

The wire tension becomes $T = ks + f$. On the way back, friction works against the spring, so with $e = E/2n$ as the energy per spring, the rebound speed is:

```math
v_{\text{rebound}} = v \cdot \frac{\sqrt{f^2 + 2ke} - 2f}{\sqrt{2ke}}
```

![Rebound speed vs. clamp friction](figures/fig5_rebound_vs_clamp_friction.png)

*Figure 5. Rebound speed after a 30 mph impact with 6 wires loaded. The dashed line marks the least friction that keeps a 60 kg emu within the springs' 1.22 m limit, about 57 N.*

| Friction per spring | 40 kg: peak | 40 kg: rebound | 60 kg: stretch | 60 kg: peak | 60 kg: rebound | Sag left in fence |
|---|---|---|---|---|---|---|
| 0 N | 9.7 g | 30 mph | 1.33 m (too far) | 8.5 g | 30 mph | none |
| 57 N | 9.3 g | 24 mph | 1.22 m | 8.3 g | 25 mph | up to 1.1 m |
| **100 N** | **9.2 g** | **20 mph** | **1.15 m** | **8.1 g** | **21 mph** | **up to 1.4 m** |
| 200 N | 8.9 g | 10 mph | 0.99 m | 8.0 g | 14 mph | up to 2.0 m |
| 300 N | 8.9 g | 2 mph | 0.86 m | 7.9 g | 6 mph | up to 2.5 m |

Friction lowers the peak force here, even though it adds tension. It absorbs energy starting at impact, so the fence deflects less, the wire stays at a lower angle, and less of its pull points at the emu. This stops being true if the clamp is too tight: at about 800 N, the 40 kg emu is over 10 g again.

**Target: at least 100 N of friction per spring.** This is the drag on the strap, not how hard the clamp squeezes. Step 9 sets the squeeze at 250 N, which gives 100 N of friction when wet and 150 N when dry. More friction would cut the rebound further, but the springs can't pull back through the clamp once their force drops below $f$, so the fence is left loose. 100 N keeps the sag low while leaving some margin on spring stretch.

The same setup, 6 wires and 100 N per spring, also holds for lighter adults:

| Emu | Spring stretch (max 1.22 m) | Peak | Rebound |
|---|---|---|---|
| 30 kg | 0.76 m | 9.9 g | 18 mph |
| 36 kg (average in the 1964 study) | 0.85 m | 9.4 g | 19 mph |
| 40 kg | 0.91 m | 9.2 g | 20 mph |
| 60 kg | 1.15 m | 8.1 g | 21 mph |

**Takeaway:** with 6 wires and 100 N of friction per spring, the fence stays under 10 g for emus from 30 to 60 kg on paper. The margin at 30 kg is very thin. Rebound is lower, but still about 20 mph, so it isn't fully solved.

## Step 9: Fence layout and CAD

![CAD model of one fence section](figures/fig6_fence_section.png)

*Figure 6. One 10 m section, modeled in Onshape and seen from the side the emu hits. The gray panels stand in for mesh.*

[Open the model in Onshape](https://cad.onshape.com/documents/e6da6edb196c7f0e514a184f/w/4f256ba15c4d1dfea6b7014e/e/79921246d74251e6357b98ff) or [download the STEP file](cad/emu_fence_section.step).

| Part | Size | Basis |
|---|---|---|
| Posts | 10 m apart, 0.2 m diameter, 2.0 m above ground and 0.9 m below | [Queensland's emu farming code](https://www.detsi.qld.gov.au/_global/policy-register/policy-register-pdf?getdoc=1967&name=cp-wl-emu.pdf): fence at least 1.9 m tall, line posts at most 10 m apart, timber strainer posts at least 200 mm across and 900 mm deep |
| Wires | 9 wires, 0.083 m apart, from 0.49 to 1.15 m high | Centered on the emu's mass, see below. The 2.5 mm diameter is assumed. |
| Springs | 27 in (0.686 m) at rest, one at each end of every wire | [Supplier listing](https://americandoorsupply.com/collections/garage-door-extension-springs). The 38 mm diameter is assumed. |
| Webbing | 50 mm wide, on the emu's side of each wire | Assumed |
| Mesh | Ground to 0.48 m, and 1.16 to 2.0 m | Assumed. Meant to catch the legs, neck, and head. |

**Wire height.** An [emu running model](https://www.biorxiv.org/content/10.1101/2024.01.17.575928v1.full) built from one 38 kg bird gives a hip height of 0.84 m, with the center of mass of the torso, head, and neck about 2 cm below the hips. The wires are centered at 0.82 m, so the push lands near the center of mass.

**Wire spacing.** An emu body is assumed to be 0.5 m tall. At 0.083 m spacing, a body that size loads 6 or 7 wires wherever it lands in the band.

### Friction clamp

![Friction clamps on one post](figures/fig7_friction_clamp.png)

*Figure 7. The back of one post. Each spring (gray) has a strap (black) running beside it, squeezed between two pads.*

As a spring stretches, its strap slides through the pads. A strap was chosen over a rod because of its pliability, and its spare 1.22 m can fold behind the post. Both pads rub, so with clamp squeeze $N$ and friction coefficient $\mu$:

```math
f = 2\mu N
```

Step 8 set a target of at least 100 N of friction. A clamp set to exactly that when dry would lose friction in the rain, so the squeeze is sized for wet pads instead. A squeeze of 250 N gives 100 N wet ($\mu = 0.2$) and 150 N dry ($\mu = 0.3$). Both coefficients were assumed. Step 11 tests the dry one. The wet one is still a guess.

| Emu | 6 wires, wet | 6 wires, dry | 7 wires, wet | 7 wires, dry |
|---|---|---|---|---|
| 30 kg | 9.9 g | 9.8 g | **10.4 g** | **10.2 g** |
| 36 kg | 9.4 g | 9.3 g | 9.9 g | 9.7 g |
| 40 kg | 9.2 g | 9.0 g | 9.6 g | 9.4 g |
| 60 kg | 8.1 g | 8.0 g | 8.5 g | 8.4 g |

These numbers, and the rebound speeds below, can be reproduced with [`fence.py`](fence.py).

Spring stretch stays within the 1.22 m limit in every case. The largest is 1.15 m. Rebound is about 11 to 21 mph, and the fence can be left with up to 1.7 m of sag. It also needs about 3.6 m of clear space behind it.

**Takeaway:** on paper, this layout keeps emus from about 35 to 60 kg under 10 g, wet or dry. Lighter birds that load 7 wires go slightly over.

**Not in the model yet:** the plate joining each strap to its wire, the spare strap, the clamp's bolts, and how the mesh attaches.

## Step 10: Checking with a simulation

[`simulate.py`](simulate.py) steps through the impact 0.0001 s at a time instead of using the energy equations. For a 40 kg emu on 6 wires with 100 N of friction, it gives the same peak (9.2 g) and rebound (about 20 mph) as Step 8. With no friction, the emu leaves at the same 30 mph it came in at, so the simulation conserves energy.

![Deceleration vs. time](figures/fig8_deceleration_vs_time.png)

*Figure 8. Deceleration of a 40 kg emu with 6 wires loaded. The sharp drop is the moment the emu turns around and friction switches direction. A real clamp would round it off.*

The deceleration builds at up to about 47 g per second. The 1969 sled tests ramped at about 250 g per second, so this is a slower ramp, but that doesn't show the neck is safe. This check uses the same assumptions as Step 8, and it ignores the mass of the wires, which would make first contact sharper.

## Step 11: Testing the friction clamp

The clamp depends on a guess: $\mu = 0.3$ when dry. This test checks it with a small version of the clamp homemade.

![Clamp test setup](figures/fig9_clamp_test_setup.jpg)

*Figure 9. The clamp loaded with 55 lb. The strap comes out from between two layers of mousepad rubber.*

**Setup.** A 1 in wide strap was folded into a U and sandwiched between two layers of mousepad rubber, each wrapped around a cutting board. Weights on top supplied the squeeze $N$. A luggage scale (1 lb marks) pulled on the bend of the U, and the pull $F$ was read just as the strap started to slip. The top board and its rubber weigh about 2 lb, so that is included in the squeeze. Both sides of the strap rub, so:

```math
\mu = \frac{F}{2N}
```

| Weight added | Total squeeze, $N$ | Pulls | Average pull, $F$ | $\mu$ |
|---|---|---|---|---|
| 0 lb | 2 lb (9 N) | 1 lb | 4 N | 0.25 (rough) |
| 10 lb | 12 lb (53 N) | 10, 9, 9 lb | 42 N | 0.39 |
| 25 lb | 27 lb (120 N) | 17, 17, 18 lb | 77 N | 0.32 |
| 35 lb | 37 lb (165 N) | 23, 23, 22 lb | 101 N | 0.31 |
| **55 lb** | **57 lb (254 N)** | **35 lb** | **156 N** | **0.31** |

Practice pulls used to work out how to read the scale aren't included.

![Slip force vs. clamp squeeze](figures/fig10_slip_force_vs_squeeze.png)

*Figure 10. Every recorded pull, compared with the $\mu = 0.3$ the design assumed.*

**Takeaway:** at 254 N of squeeze, almost exactly the 250 N the design calls for, the strap slipped at about 156 N. The design assumed 150 N. For these materials, $\mu = 0.3$ was a good guess for a dry clamp.

**What this doesn't show:**

- **Wet friction.** The design is sized for $\mu = 0.2$ in the rain, and that hasn't been tested.
- **Friction while sliding.** These numbers are for the moment the strap starts to slip. In the fence, the strap keeps sliding, fast, and that friction could be different. In the 10 lb pulls, the force dropped after the slip.
- **The real materials.** The strap was sold as nylon, but its threads floated in soapy water after being pushed under. Nylon should sink, so it's probably polypropylene. The pads were mousepad rubber.
- **Repeatability at full squeeze.** The 55 lb test was one pull.

## Would it actually be safe for the emu?

Not proven. Staying under 10 g only covers how quickly the emu stops. Open problems:

- **Rebound.** Even with the friction clamps, the fence throws the emu back at up to about 21 mph.
- **Repeat hits.** The clamps can leave up to 1.7 m of sag. A second hit on a loose fence hasn't been analyzed.
- **Contact pressure.** Thin wire may cut or tangle the bird. The webbing spreads the load, but the pressure on the bird hasn't been calculated.
- **Uneven loading.** The check assumes every wire shares the hit equally. A real emu would load some wires more than others.
- **Spring speed.** Garage door springs are made for slow, repeated motion, not a 13.4 m/s impact.

**The 10 g limit is still assumed.** No measured injury limit for emus or ostriches was found. In a [1969 study](https://saemobilus.sae.org/content/690817), human volunteers stopped at a nominal 10 g had no loss of consciousness or neurological deficit, but peak acceleration at the mouth reached 47.8 g. An emu's long neck could make this worse, so keeping the body under 10 g doesn't show that the neck is safe.

## Assumptions and limitations

- The emu hits the fence head-on, at mid-span, at full speed. This is the worst case for speed.
- The 10 g limit is a placeholder, not a measured injury threshold.
- The 0.5% steel limit is a rough estimate. It depends on the wire and will be replaced with a datasheet value.
- The posts are rigid, and the wire starts straight with no pre-tension.
- In Step 6, the steel wire doesn't stretch, the springs are linear and start slack, and wire and spring mass are ignored.
- The dry friction coefficient (0.3) matches one small test of when the strap starts to slip. The wet one (0.2) is assumed.
- In Step 8, friction is constant. A real clamp could grab harder at first or slip unevenly.
- Emus lighter than about 30 to 35 kg, such as young birds, would go over 10 g, depending on how many wires they load.
- The mass of the wires, webbing, and mesh is ignored. It would add to the force at first contact.
- The mesh is assumed to move with the wires and carry no load.
- The cubic wire model is a small-angle approximation, so it's less accurate at close post spacing.

## Next steps

- [x] Impact force vs. stretch
- [x] Replace the ideal spring with a wire model
- [x] Wire stretch and tension vs. post spacing
- [x] Compare three fence designs
- [x] Check a range of emu weights and deceleration limits
- [x] Add friction damping (first pass)
- [ ] Reduce rebound and sag further
- [x] Cover the bare wire with webbing and add mesh (layout only)
- [ ] Check contact pressure from the webbing
- [ ] Find a sourced injury limit to replace the 10 g placeholder
- [x] CAD model of one fence section
- [x] Test the clamp's dry friction
- [ ] Test the clamp wet, and measure friction while the strap slides
- [ ] Test other straps, including one confirmed to be nylon
