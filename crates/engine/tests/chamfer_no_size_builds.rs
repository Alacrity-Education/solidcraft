//! solidcore#3328: a chamfer refused as too large whose search for a smaller size builds
//! nothing, the smallest size failing in SMLib, was still refused as "larger than the faces
//! beside its edges allow", which sends users after smaller sizes that fail too. The message
//! for a search that builds nothing is pinned in `doc::eval`'s tests
//! (`a_failure_at_every_size_tried_is_that_failure_not_too_large`).
//!
//! The part: a 20 mm cube with r 2 rounds on two top edges meeting at a corner, and a chamfer on
//! the upright edge below that corner, ending in the rounds' corner. Tangent propagation adds
//! the mitre edge where the two rounds meet (on the plane x + y = 20), which runs on from the
//! upright edge's top at (20, 0, 18) up to (18, 2, 20). Every size of that chamfer failed while
//! the mitre edge's chamfer was sized at the wedge at its middle: its offsets then differed from
//! the upright edge's, whose faces meet square, at the vertex they share. Sized where its wedge
//! is narrowest (square, at that vertex; issue 25654 of tangency-labs/solidcraft) the two agree
//! there and the chamfer builds.
use serde_json::{Value, json};
use solidcraft_engine::Session;

fn run(s: &mut Session, id: &str, p: Value) {
    if let Err(e) = s.execute(id, &p) {
        panic!("{id} {p}: {e}");
    }
}

fn cube_with_a_rounded_corner() -> Session {
    let mut s = Session::default();
    run(&mut s, "solid.box", json!({"length": 20, "width": 20, "height": 20, "corner": [0, 0, 0], "operation": "new", "body_name": "B"}));
    run(&mut s, "solid.fillet", json!({"edges": [[10, 0, 20], [20, 10, 20]], "radius": 2}));
    s
}

fn volume(s: &Session) -> f64 {
    s.model.state().bodies.iter().filter_map(|b| solidcraft_kernel::measure(&b.body).ok()).map(|m| m.volume).sum()
}

/// A chamfer of distance d takes the triangle of legs d along the upright edge (18 mm long
/// below the rounds): 9 d². On the mitre edge both offsets are d (the faces meet square where
/// it starts), so the spine is where the rounds' cylinders offset to radius 2 - d meet, the
/// point at angle t (from the upright edge's top) at height 18 + (2 - d) sin t, and each
/// section is the chord between the spine's two feet, at height z = 18 + 2 sin t. In the plane
/// at that height both rounds are straight lines meeting square at the mitre edge, and the
/// chord cuts the right triangle of legs d cos t from them: the mitre's part is the integral of
/// (d cos t)² / 2 dz, dz = 2 cos t dt, over t from 0 to pi / 2: 2 d² / 3. For d = 1 the chamfer
/// removes 29 / 3 mm³.
#[test]
fn a_chamfer_running_on_into_a_mitred_round_corner_removes_its_two_triangles() {
    let mut s = cube_with_a_rounded_corner();
    let before = volume(&s);
    run(&mut s, "solid.chamfer", json!({"edges": [[20, 0, 10]], "distance": 1}));
    let removed = before - volume(&s);
    let expected = 29.0 / 3.0;
    assert!((removed - expected).abs() < 1e-6, "removed {removed}, expected {expected}");
}

/// A chamfer of 4 does not fit: the spine's cylinders would have the radius 2 - 4. Its
/// refusal names a distance below the rounds' radius 2.
#[test]
fn a_chamfer_past_the_rounds_radius_is_refused_naming_a_distance_below_it() {
    let mut s = cube_with_a_rounded_corner();
    let e = s.execute("solid.chamfer", &json!({"edges": [[20, 0, 10]], "distance": 4})).expect_err("built").to_string();
    assert!(e.contains("larger than the faces"), "{e}");
    let fits: f64 = e
        .split("the largest distance that fits is ")
        .nth(1)
        .and_then(|rest| rest.split(" mm").next())
        .and_then(|x| x.parse().ok())
        .unwrap_or_else(|| panic!("no distance named: {e}"));
    assert!(fits > 0.0 && fits < 2.0, "{e}");
}
