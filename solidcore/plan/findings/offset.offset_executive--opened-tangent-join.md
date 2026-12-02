# offset.offset_executive: a moved face that leaves the faces it was tangent to (the opened tangent join)

What the local operation builds when a face is moved along its normals away from a face it was
tangent to, what is proved about it, and what the code checks. The case is a round between a
block's side and its top, moved in by `d`: its cylinder of radius `r` becomes the cylinder of
radius `r − d` about the same axis, which reaches neither plane. The test is
`a_round_moved_in_stops_short_of_the_faces_it_was_tangent_to`
(`crates/solidcore-ops/src/offset/tests.rs`).

Notation: `S_G` is the kept face's surface, `S_F` the moved face's, `E(s)` their common edge,
`n(s)` their common unit normal along it, `S_F^d = { x + d n_F(x) }` the moved face's new
surface, `E_d(s) = E(s) + d n(s)`.

## 1. The wall

**Theorem 1.** Let `S_G` and `S_F` be regular C² surfaces that touch along a regular C¹ curve
`E`: `E(s)` lies on both and their unit normals agree there. Let `d` be such that
`(1 − d κ₁)(1 − d κ₂) ≠ 0` for the principal curvatures of `S_F` along `E` (the offset is
regular there). Then:

1. `E_d` lies on `S_F^d`, and the normal line of `S_F^d` at `E_d(s)` is the line along `n(s)`.
2. The surface `W(s, t) = E(s) + t d n(s)`, `0 ≤ t ≤ 1`, holds `E` (at `t = 0`) and `E_d` (at
   `t = 1`). Where it is regular it meets `S_G` along `E` and `S_F^d` along `E_d` at a right
   angle.
3. `W` is regular at `(s, t)` exactly where `(1 − t d κ_n(s), t d τ_g(s)) ≠ (0, 0)`, with
   `κ_n` and `τ_g` the normal curvature and the geodesic torsion of `E` on `S_F`. Along a
   straight `E` with one normal direction (a plane, cylinder or cone touching another surface
   along a ruling) `κ_n = τ_g = 0`, and `W` is a strip of the plane through `E` along `n`,
   regular for every `d`.
4. Where `S_F^d` and `S_G` have no common point near `E`, no extension of either surface gives
   the two faces a common edge there.

*Proof.* (1) The offset map `Φ(x) = x + d n_F(x)` has differential `I − d W_x` on the tangent
plane `T_x`, `W_x` the shape operator, which maps `T_x` to itself. Where `I − d W_x` is
invertible on `T_x` (its determinant is `(1 − d κ₁)(1 − d κ₂)`), the tangent plane of `S_F^d`
at `Φ(x)` is `T_x`, so its normal line is that of `S_F` at `x`. At `x = E(s)` that line is
along `n(s)`.

(2) `W_t = d n(s)` at every `t`. A normal `ν` of `W` is square to `W_t`, so `ν · n(s) = 0`. The
normal of `S_G` at `E(s)` is `n(s)`, and by (1) so is that of `S_F^d` at `E_d(s)` up to sign.
Two surfaces whose normals are square to each other meet at a right angle.

(3) Take `E` by arc length with the Darboux frame `(T, g, n)`, `g = n × T`. Along a curve on a
surface `n′ = −κ_n T − τ_g g`. So `W_s = (1 − t d κ_n) T − t d τ_g g` and
`W_s × W_t = −d ((1 − t d κ_n) g + t d τ_g T)`, which vanishes only where both coefficients
do. `n′` is the same for `S_G` and `S_F`, since `n` is one field along `E`.

(4) An edge between the two faces is a curve of `S_F^d ∩ S_G`, which is empty there. ∎

**What decides the wall.** By (4) the two surfaces cannot close the body, so a third surface
joins `E` to `E_d`. It is not determined by `S_G` and `S_F^d` alone: any surface through both
curves closes the gap. The kernel takes `W`, the set the edge sweeps as the face goes to its
offset along its normals (`x + t d n_F(x)`, `t` from 0 to 1). This is the step wall the local
operation already builds for a piece of a split cylinder or sphere moved off the piece it was
split from, and the cap the shell builds at a tangent edge of an open face. The choice rests
on two premises: the kept face keeps its surface and its edge, and the moved face takes
exactly its offset surface. Without the second the round can change its radius and stay
tangent; without the first the tangent faces can move with it.

The wall is part of the boundary of the set `Σ` the whole face sweeps (Lemma 1), but the
result is not the body less `Σ`, or plus it. Across an edge where the faces meet at an angle
the kernel runs the neighbour's surface on to the moved one, which takes away or adds more or
less than `Σ` there. And outward the two new surfaces of a tangent edge cross, so there is no
wall at all: the kept faces are run on to the moved surface and cut it, leaving two creases.
Inward and outward are different kinds of result.

**Lemma 1 (the swept set's boundary).** Let `F` be a compact piece of `S_F` with a piecewise
C¹ boundary, and let `Ψ(x, t) = x + t d n_F(x)` be one-to-one on `F × [0, 1]` with
`det(I − t d W_x) ≠ 0` there. Then the boundary of `Σ = Ψ(F × [0, 1])` is
`F ∪ Ψ(F × {1}) ∪ Ψ(∂F × [0, 1])`.

*Proof.* `Ψ` is continuous and one-to-one on a compact set, so a homeomorphism onto `Σ`. Its
Jacobian determinant is `d det(I − t d W_x) ≠ 0`, so it is a local diffeomorphism at interior
points and maps the interior of `F × [0, 1]` onto an open set (invariance of domain). The
boundary of `Σ` is therefore the image of the boundary of `F × [0, 1]`. ∎

The part of `Ψ(∂F × [0, 1])` over `E` is `W`.

**What the code checks.**
- Nothing certified decides the wall. It is built by `create_step_wall`
  (`offset/offset_geometry_creation.rs`), the ruled surface between the two offset edges,
  where `is_step_across_edge` finds the faces parallel across the edge and apart. That test
  reads 11 points of the edge. It is older than this record and is not a certificate; see §5.
- `local_extension_reach` (`offset/offset_executive/reach.rs`) does prove, in rounded
  interval arithmetic, on each piece of the edge it marks apart, that the plane's trace in
  the normal section passes the quadric farther than the body's tolerance (`plan_of`). It
  lists the edge in `LocalReach::apart` when some piece is so, not only when every piece
  is, and nothing outside the reach reads that list.
- The offset regular along the edge: a move by the radius or more is refused before any of
  this (`OffsetFailure::MoveCollapses`).

## 2. The wall's ends

Where `E` is straight and `n` one direction, `W` lies on a plane `Π`. At an end `V` of `E` a
third face `N` meets the two. `G` and `N` keep their surfaces, so they keep their edge, which
ends at `V`. The moved face's edge with `N` is a curve of `S_N ∩ S_F^d`. It ends at a point `P`
of `Π` where the rail `E_d`, run straight on along `S_F^d`, meets `S_N`. `P` is not `V + d n(V)`
unless `N` is square to `E` there.

The hypothesis is that `G` and `N` both keep their surfaces: of the faces at `V` only `F`
moves. Where `N` moves too (a piece of a split face and the side its step ends on, moved
together), both of the wall's edges run on and its end goes with them; that is not this
statement's case, and the gap is closed as any other loop gap is.

**Theorem 2.** Let `c` be a curve of `S_N ∩ Π` from `V` to `P`, and let the straight segment
from `E_d`'s end to `P` lie on `S_F^d`. Then `c` bounds `N` and the wall between `V` and `P`,
the rail from `E_d`'s end to `P` bounds the moved face and the wall, and the wall is the
region of `Π` inside the loop of `E`, `c`, the rail and the wall's other end. Each side of the
loop lies on the wall's surface and on the surface of the face across it.

*Proof.* `E ⊂ S_G ∩ Π` and `E_d ⊂ S_F^d ∩ Π` by Theorem 1. The stretch from `E_d`'s end to `P`
is on `Π`, being on the line of `E_d`, and on `S_F^d` by hypothesis. `c ⊂ S_N ∩ Π` by
hypothesis. ∎

**What the code checks** (`offset/offset_executive/step_gaps.rs`).
- The wall on a plane: `sides_plane`. The wall's corners span a plane, and every control point
  of its edges' curves lies within the gap's tolerance of it. The wall is ruled between two of
  those edges, and a point between two points within a tolerance of a plane is within that
  tolerance of it.
- `c`: `step_wall_section_bridge` intersects `N`'s extended surface with `Π` and keeps the one
  piece between `V` and `P` whose control polygon lies within the tolerance of `Π`
  (`held_section`, which bounds the piece there by the convex hull property). That the piece
  lies on `S_N` is the intersection's own tolerance, a quarter of the gap's. It is not proved
  again here.
- The stretch on `S_F^d`: `chord_on_surface`, a proved bound on the distance of the whole
  segment from the extended surface, as for every straight bridge of `close_loop_gap`.
- Only `F` moves at `V`: `step_wall_of_rail` takes the moved face's edge as the wall's rail
  only where the face it is on is the one moved face at the gap's vertex.
- The loop closed: `step_wall_remade` refuses (`LoopGapUncertified`) unless each side ends
  where the next starts within the tolerance.

Theorem 2 shows only that each side of the loop lies on the two surfaces named. Not proved,
by it or by these checks: that the loop does not cross itself, that the curve from `V` to
`P` is the piece of the section inside `N`'s face, and that the wall lies on the material's
side. The operation's own gate (the manifold check of the built body) decides the
result as a whole.

## 3. The reach beside an opened join

The reach bounds how far a face's surface is extended before the new surfaces are
intersected. Three closed forms were missing for this case, each stated with its proof in the
doc comment of its function in `offset/offset_executive/reach.rs`.

**Lemma 2 (`plane_clear_of_quadric`).** A plane `ν·(x − o) = 0` and a cylinder (origin `c`,
axis `a`, radius `r`) have no common point within `D` of `p`, and are farther apart than
`tol` there, where `(|h| − |ν·a| |a| (|p − c| + D)) / |ν| > |r| + tol`, `h = ν·(o − c)`. Two
surfaces with no common point share none with a third, so no three surfaces meet at a corner
where two are so apart.

*Proof.* For `x` on the plane and `v = x − c`: `ν·v = h`. With `P v = v − a (a·v)`,
`ν·P v = h − (ν·a)(a·v)`, so `|ν| |P v| ≥ |h| − |ν·a| |a| |v|` and `|v| ≤ |p − c| + D`. A
point of the cylinder has `|P v| = |r|`. ∎

With `ν·a = 0` exactly the bound holds for every `D`. Otherwise the decision holds in a ball
about `p`, and `local_extension_reach` takes it only where the face's extension lies inside
(`Horizon`, `extension_within`), as it does for near-parallel cones. The ball is taken only
for an axis within the tangency tolerance of lying along the plane. A cylinder that really
leans crosses the plane (a hole drilled at an angle), and its corner with the plane and a
third surface exists, farther from the old vertex than the ball once the plane has moved:
the corner's certificates find it. Taking the ball there refused a top moved up 5 over an
upright and a leaning hole whose mouths cross, which built before; the test
`a_top_shared_by_an_upright_and_a_leaning_hole_moves_up_with_both` holds it.

**Lemma 3 (`straight_edge_meets_quadric`).** Let a kept edge's curve lie within `dev` of the
line `x₀ + τ u`, and let `F(τ) = A τ² + B τ + C` be a cylinder's or sphere's function along
it. Every point of the curve on the quadric is within `dev` of a point of the line whose
parameter is a root of `A τ² + B τ + C′` for some `|C′ − C| ≤ (2 |r| + dev) dev`.

*Proof.* The distance `ρ` from the axis (or the centre) changes by at most the distance
moved. A point `y` of the curve on the quadric has `ρ(y) = |r|`. The line's point `x` nearest
`y` has `|x − y| ≤ dev`, so `|ρ(x) − |r|| ≤ dev` and
`|F(x)| = |ρ(x) − |r|| (ρ(x) + |r|) ≤ dev (2 |r| + dev)`. ∎

The kept edge's line and `dev` come from `straight_edges_between`. An edge whose curve is a
line is read by its definition, between its two ends on the edge. Its NURBS form can run far
past the edge (an unbounded line's control points lie at the ends of its whole domain), and
pieces cut from that form carried a rounding of 2.4·10⁻⁵ on the block read back from its
record, above that body's tolerance of 10⁻⁵, so the edge was not taken as straight and the
corner was refused. The test
`a_round_moved_in_on_a_body_read_from_its_record_stops_short_the_same` holds this.

This decides the corner of a kept plane, the kept round tangent to it and a moved quadric. The
three surfaces' Jacobian is singular along the whole tangent line, so no Newton-type
certificate proves that meeting.

**Lemma 4 (`pair_cover`).** Two cylinders with unit axes `â₁`, `â₂`, `s = |â₁ × â₂| > 0`,
`c = â₁·â₂`, whose points are within `r₁` and `r₂` of their axes, have every common point
within `√(((r₂ + r₁ |c|) / s)² + r₁²)` of the point `X` of the first axis nearest the second.

*Proof.* With `n̂ = â₁ × â₂ / s`, `b₁ = n̂ × â₁`, `b₂ = n̂ × â₂`, write a common point as
`X + α â₁ + β b₁ + γ n̂`. Its distance from the first axis is `√(β² + γ²) ≤ r₁`. The second
axis passes through `X + g n̂` along `â₂`, so the point's distance from it is at least its
part along `b₂`, `|α (â₁·b₂) + β (b₁·b₂)| = |−α s + β c| ≤ r₂`. Hence
`|α| ≤ (r₂ + r₁ |c|) / s`, and `α² + β² + γ² ≤ ((r₂ + r₁ |c|) / s)² + r₁²`. ∎

The meeting of the two surfaces in any normal section of their old edge, if there is one, is a
common point, so it lies in that ball. Near the end of the old edge at the faces the round
left, the normal sections meet the new curve nowhere, and one section touches it. Krawczyk's
operator proves neither. The ball bounds those pieces, and only on an edge where the
certificate proves a meeting on some other piece: an edge with no proved meeting anywhere (a
cylinder moved clear of the one across it) is refused as before.

## 4. What is not covered

- A wall that is not on a plane: a round along a curved edge moved off its support. Theorem 1
  holds, and the wall is built where its two rails end at lines of the wall. An end that is a
  curve of the wall and a third face is not constructed: `step_wall_section_bridge` takes
  plane walls only.
- A cone as the moved or kept quadric in Lemmas 2 to 4.
- A wall whose rail is cut short: where the moved face's edge reaches the face at the wall's
  end sooner than the kept face's does (two rounds meeting at a re-entrant mitre, one moved
  in), the wall is left as the old rectangle and the built body fails the manifold check
  (`Unsound`), a refusal without a named cause.
- Two rounds that meet at a mitre moved in together: refused by the same check.
- The same round moved out where it meets another at a mitre: refused by the reach.
- The class of a face in the result can change with the distance: at very small and at
  large moves a cylinder of the result is stored as a rational B-spline, with the right
  volume and counts.
- A moved face that is a torus, a blend with no exact class or a B-spline beside the join: the
  reach refuses these before the wall is asked for.

## 5. Open

`is_step_across_edge` decides from 11 points of the edge that the faces stand apart along
their normals. Theorem 1's hypotheses are stronger and nearly available: the reach proves
pieces of the edge apart, and the moved face's surface is known to be its offset. The reach
would have to say when every piece of an edge is apart (today it says when some piece is),
and pass that to the executive as it passes the edges that cross; the sampled test could then
be replaced.

Three places are built as one construction tried after another fails, which the kernel's
rules ask to avoid: the ball of Lemma 4 is a second pass over an edge the certificate left
unproved; the wall's section is sought after an offset face's plane gave none; and the wall
is built ruled and made again where its end moved. Each wants deciding from the geometry
first.

## 6. Sources

The proofs above use only the shape operator of a parallel surface and the Darboux frame of a
curve on a surface. Theorem 1 (1) is Patrikalakis and Maekawa, *Shape Interrogation for
Computer Aided Design and Manufacturing*, §11.3.1, eqs. (11.17) to (11.23): the offset's
normal is the surface's up to the sign of `(1 + d κmax)(1 + d κmin)` (their curvature sign is
the opposite of this page's); §11.3.2, eq. (11.28), is where the offset is singular. The
Darboux frame is in do Carmo (`docs/offset-and-shell.md`, reference 13). Rossignac and
Requicha (reference 5 there), §4.1, leave an edge between tangent faces without an offset of
its own, which holds when both faces move by one distance; the case of one face moving is not
treated there, and Lemmas 2 to 4 are proved here, not cited.
