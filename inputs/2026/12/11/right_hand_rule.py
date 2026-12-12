# Copyright © 2026-present CAehi.us
# SPDX-License-Identifier: LicenseRef-CAehi-Property-1.0
"""right_hand_rule -- show the interactive 3D right-hand-rule model in a notebook.

Works in Google Colab, Jupyter Notebook / JupyterLab and VS Code notebooks.
Needs only the standard library and IPython; the 3D drawing runs in the
browser with three.js, loaded from cdnjs.cloudflare.com (internet required).

Quick start
-----------
    from right_hand_rule import show
    show()                                     # point rule, right hand, 3D view
    show(mode="curl", hand="left", view="top") # start somewhere else
    show(controls=False, caption=False, height=320)   # bare model, e.g. for a slide

    from right_hand_rule import to_html, save
    page = to_html(mode="curl")                # a complete standalone HTML page (str)
    save("right_hand_rule.html")               # write it to disk, open in any browser

In Colab, either upload this file and `from right_hand_rule import show`, or
paste the whole file into one code cell and run it.

How it works
------------
`to_html()` builds a full HTML document: a <script> tag for three.js r128,
the widget's JavaScript (WIDGET_JS below, documented inline) and one line
that calls createRightHandRule(...) with your options. `show()` puts that
document inside an <iframe srcdoc="..."> and displays it with
IPython.display.HTML. The iframe keeps the widget's CSS and scripts apart
from the notebook's own page, so several copies can sit in one notebook.

Changing the model
------------------
All geometry lives in WIDGET_JS. Useful places to start:
  * handFingers() / handCurl()   finger positions, lengths and radii
  * straight(root, dir, L)       bone proportions (49% : 29% : 22%)
  * joint(...)                   knuckle bumps and skin creases
  * AXIS_COLOR, SKIN, CAPTIONS   colours and caption text
Coordinates are z-up (maths/CAD convention), not three.js's usual y-up.
"""
import html as _html
import json as _json

__all__ = ["show", "to_html", "save", "WIDGET_JS", "THREE_URL"]

THREE_URL = "https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js"

_MODES = ("fingers", "curl")
_HANDS = ("right", "left")
_VIEWS = ("iso", "top", "front")

# The widget's JavaScript, documented inline (same source as the web page).
WIDGET_JS = r"""
/*
 * right_hand_rule widget  --  an interactive 3D model of the right-hand rule
 * ==========================================================================
 *
 * WHAT IT IS
 *   A drag-to-rotate 3D scene: red/green/blue x/y/z axes (the CAD convention
 *   "RGB = XYZ") and a stylised hand built from simple shapes. Buttons switch
 *   between two versions of the rule and between a right and a left hand:
 *
 *     Point rule  index finger -> +x, other three fingers -> +y, thumb -> +z
 *     Curl rule   fingers curl from +x toward +y, thumb -> +z
 *     Left hand   the hand AND the y axis are mirrored, giving a
 *                 left-handed coordinate system (x and z stay put, y flips).
 *
 * DEPENDENCY
 *   three.js r128 (UMD build), loaded in a script tag before this file, from
 *     https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js
 *   Only core three.js is used (no OrbitControls etc.), so any r12x build works.
 *
 * API
 *   const w = createRightHandRule(rootElement, options)
 *
 *   options (all optional):
 *     mode      'fingers' | 'curl'           which rule to show      (default 'fingers')
 *     hand      'right'   | 'left'                                   (default 'right')
 *     view      'iso' | 'top' | 'front'      camera preset           (default 'iso')
 *     height    number (px) or CSS length    height of the 3D stage  (default 420)
 *     controls  boolean                      show the button bar     (default true)
 *     caption   boolean                      show the caption line   (default true)
 *     THREE     the three.js namespace, if it is not on window.THREE
 *
 *   returns an object with:
 *     setMode('fingers'|'curl'), setHand('right'|'left'), setView('iso'|'top'|'front')
 *     state     the live {mode, hand} object (read-only by convention)
 *     scene, camera, renderer   the three.js objects, for your own additions
 *     dispose() stop the render loop and remove the widget
 *
 * COORDINATES
 *   The scene uses the maths/CAD convention: z is UP (camera.up = +z), not
 *   three.js's usual y-up. All hand geometry below is written in that frame.
 *   One unit is roughly the length of one finger bone segment.
 *
 * FILE MAP
 *   1. constants (colours, captions, camera presets, CSS)
 *   2. createRightHandRule()
 *      2a. DOM: stage, badge, caption, buttons
 *      2b. three.js renderer, camera, lights
 *      2c. geometry helpers: rod, ball, blob, box, nail, joint, finger, slab
 *      2d. axes
 *      2e. the two hands: handFingers() (point rule) and handCurl()
 *      2f. state -> scene (apply), buttons, mouse/touch drag, resize, render loop
 */
(function (global) {
  'use strict';

  /* ---------------------------------------------------------------------
   * 1. Constants
   * ------------------------------------------------------------------- */

  // Axis colours follow CAD tools (Onshape, Fusion, Blender): x red, y green, z blue.
  var AXIS_COLOR = { x: 0xE24B4A, y: 0x2f9a3e, z: 0x378ADD };
  var SKIN = 0xE9B795;        // flat skin tone
  var CREASE = 0xB9805F;      // darker skin for knuckle creases
  var NAIL = 0xFFF1EC;        // pale nail colour
  var CURL_ARROW = 0x7F77DD;  // the purple "curl" arrow

  // Camera presets: [azimuth, elevation] in degrees, measured around the z axis.
  //   iso   three-quarter view that shows every finger
  //   top   looking straight down -z: x right, y up (the textbook xy-plane)
  //   front looking along +y
  var VIEWS = { iso: [28, 24], top: [-90, 88], front: [-90, 6] };

  // Caption text for each (mode, hand) pair.
  var CAPTIONS = {
    'fingers-right': 'Index finger along +x, the other three fingers along +y, thumb along +z. ' +
                     'That is x × y = z, the right-handed system your CAD program uses.',
    'curl-right':    'Grip the z-axis. Your fingers curl from +x toward +y, and your thumb points to +z. ' +
                     'From the top view, x to y turns counterclockwise.',
    'fingers-left':  'Left hand, left-handed axes: index along +x, the other three fingers along +y, thumb along +z. ' +
                     'Compare with Right: x and z stay put, but +y has flipped to the other side. ' +
                     'Some game engines, like Unity, use this system.',
    'curl-left':     'Left hand, left-handed axes: fingers curl from +x toward +y, thumb along +z. ' +
                     'But from the top view, x to y now turns clockwise, the mirror image of the right-handed system.'
  };

  // Styles are scoped under .rhr so the widget can sit inside any page or notebook.
  // light-dark() picks the first colour in light mode and the second in dark mode.
  var CSS = [
    '.rhr{--rhr-ink:light-dark(#10131a,#e8eaee);--rhr-mut:light-dark(#555b66,#9aa1ad);',
    '--rhr-line:light-dark(#e3e5ea,#262b33);--rhr-chip:light-dark(#f1f2f5,#1a1f27);',
    '--rhr-bad:light-dark(#b3261e,#ff8a80);color:var(--rhr-ink);font:16px/1.55 Inter,system-ui,sans-serif}',
    '.rhr *{box-sizing:border-box}',
    '.rhr-stage{position:relative;width:100%;border:1px solid var(--rhr-line);border-radius:14px;cursor:grab;touch-action:none;overflow:hidden}',
    '.rhr-stage canvas{display:block}',
    '.rhr-sys{position:absolute;left:14px;top:12px;font-weight:500;font-size:14px;padding:6px 10px;border-radius:8px;background:var(--rhr-chip);pointer-events:none}',
    '.rhr-sys.l{color:var(--rhr-bad)}',
    '.rhr-hint{position:absolute;left:14px;bottom:10px;font-size:13px;color:var(--rhr-mut);pointer-events:none}',
    '.rhr-cap{font-size:17px;margin:14px 0;min-height:52px;max-width:70ch}',
    '.rhr-ctl{display:flex;flex-wrap:wrap;gap:14px 24px;align-items:center}',
    '.rhr-grp{display:flex;gap:6px;align-items:center;flex-wrap:wrap}',
    '.rhr-grp>span{font-size:14px;color:var(--rhr-mut);margin-right:4px}',
    '.rhr button{font:500 15px Inter,system-ui,sans-serif;min-height:44px;padding:0 16px;border-radius:10px;',
    'border:1px solid var(--rhr-line);background:transparent;color:var(--rhr-ink);cursor:pointer}',
    '.rhr button.on{background:var(--rhr-chip);border-color:var(--rhr-ink)}',
    '.rhr button:focus-visible{outline:2px solid #378ADD;outline-offset:2px}'
  ].join('');

  function injectCss() {
    if (document.getElementById('rhr-css')) return;
    var s = document.createElement('style');
    s.id = 'rhr-css';
    s.textContent = CSS;
    document.head.appendChild(s);
  }

  /* ---------------------------------------------------------------------
   * 2. The widget
   * ------------------------------------------------------------------- */
  function createRightHandRule(root, options) {
    var opts = Object.assign({
      mode: 'fingers', hand: 'right', view: 'iso',
      height: 420, controls: true, caption: true, THREE: null
    }, options || {});
    var THREE = opts.THREE || global.THREE;
    if (!THREE) throw new Error('right_hand_rule: load three.js (r128) before this script');
    injectCss();

    /* 2a. DOM --------------------------------------------------------- */
    root.classList.add('rhr');
    root.innerHTML =
      '<div class="rhr-stage" role="img" aria-label="3D model of the right-hand rule with x, y and z axes">' +
        '<span class="rhr-sys"></span>' +
        '<span class="rhr-hint">Drag to rotate. Faint lines are the negative axes.</span>' +
      '</div>' +
      (opts.caption ? '<p class="rhr-cap"></p>' : '') +
      (opts.controls ?
        '<div class="rhr-ctl">' +
          '<div class="rhr-grp"><span>Rule</span><button data-k="mode" data-v="fingers">Point</button><button data-k="mode" data-v="curl">Curl</button></div>' +
          '<div class="rhr-grp"><span>Hand</span><button data-k="hand" data-v="right">Right</button><button data-k="hand" data-v="left">Left</button></div>' +
          '<div class="rhr-grp"><span>View</span><button data-k="view" data-v="iso">3D</button><button data-k="view" data-v="top">Top</button><button data-k="view" data-v="front">Front</button></div>' +
        '</div>' : '');
    var stage = root.querySelector('.rhr-stage');
    var badge = root.querySelector('.rhr-sys');
    var cap = root.querySelector('.rhr-cap');
    stage.style.height = typeof opts.height === 'number' ? opts.height + 'px' : opts.height;

    /* 2b. Renderer, camera, lights ----------------------------------- */
    var renderer = new THREE.WebGLRenderer({ antialias: true, alpha: true }); // alpha: page shows through
    renderer.setPixelRatio(Math.min(global.devicePixelRatio || 1, 2));
    stage.prepend(renderer.domElement);

    var scene = new THREE.Scene();
    var camera = new THREE.PerspectiveCamera(32, 1, 0.1, 100);
    camera.up.set(0, 0, 1);                       // z is up (see COORDINATES above)

    scene.add(new THREE.AmbientLight(0xffffff, 0.55));
    var key = new THREE.DirectionalLight(0xffffff, 0.75); key.position.set(4, 6, 8); scene.add(key);
    var fill = new THREE.DirectionalLight(0xffffff, 0.35); fill.position.set(-5, -4, -2); scene.add(fill);

    /* 2c. Geometry helpers ------------------------------------------- */
    var V = function (x, y, z) { return new THREE.Vector3(x, y, z); };
    // DoubleSide so the mirrored (left) hand, whose triangles flip winding, still renders.
    var skin = new THREE.MeshLambertMaterial({ color: SKIN, side: THREE.DoubleSide });
    var creaseM = new THREE.MeshLambertMaterial({ color: CREASE, side: THREE.DoubleSide });
    var nailM = new THREE.MeshLambertMaterial({ color: NAIL, side: THREE.DoubleSide });
    var unitSphere = new THREE.SphereGeometry(1, 24, 16);   // shared; scaled per use

    // Cylinder from point a to point b. Radius r at a, rb (default r) at b: a taper.
    function rod(a, b, r, mat, rb) {
      var d = b.clone().sub(a), L = d.length();
      var o = new THREE.Mesh(new THREE.CylinderGeometry(rb == null ? r : rb, r, L, 20), mat);
      o.position.copy(a).add(b).multiplyScalar(0.5);
      o.quaternion.setFromUnitVectors(V(0, 1, 0), d.normalize()); // three.js cylinders point along +y
      return o;
    }
    // Sphere of radius r at p (used as joint caps so rods join smoothly).
    function ball(p, r, mat) {
      var o = new THREE.Mesh(new THREE.SphereGeometry(r, 20, 14), mat);
      o.position.copy(p);
      return o;
    }
    // Ellipsoid with semi-axes s = [sx, sy, sz] (palm pads).
    function blob(g, p, s) {
      var o = new THREE.Mesh(unitSphere, skin);
      o.position.copy(p); o.scale.set(s[0], s[1], s[2]); g.add(o); return o;
    }
    function box(g, c, s) {
      var o = new THREE.Mesh(new THREE.BoxGeometry(s[0], s[1], s[2]), skin);
      o.position.set(c[0], c[1], c[2]); g.add(o); return o;
    }

    // Local frame for something sitting on a finger:
    //   D = along the finger, N = toward the back of the finger (nail side), X = N x D.
    // makeBasis(X, N, D) maps local x->X, y->N, z->D.
    function fingerFrame(dir, nrm) {
      var D = dir.clone().normalize();
      var N = nrm.clone().sub(D.clone().multiplyScalar(nrm.dot(D))).normalize(); // make N perpendicular to D
      var X = N.clone().cross(D);
      var q = new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(X, N, D));
      return { D: D, N: N, q: q };
    }

    // Fingernail: a flattened ellipsoid on the back of the fingertip.
    function nail(g, tip, dir, nrm, r) {
      var f = fingerFrame(dir, nrm);
      var o = new THREE.Mesh(unitSphere, nailM);
      o.quaternion.copy(f.q);
      o.position.copy(tip).sub(f.D.clone().multiplyScalar(r * 0.5)).add(f.N.clone().multiplyScalar(r * 0.74));
      o.scale.set(r * 0.82, r * 0.32, r * 0.95);   // width, thickness, length (local X, N, D)
      g.add(o);
    }

    // Knuckle "roughness" at a joint: a bump on the back plus thin skin creases.
    //   size 1 = middle joint (PIP), smaller for the end joint (DIP).
    function joint(g, p, dir, nrm, r, size) {
      var f = fingerFrame(dir, nrm), k = size || 1;
      // bump: ellipsoid pushed toward the back of the finger
      var b = new THREE.Mesh(unitSphere, skin);
      b.quaternion.copy(f.q);
      b.position.copy(p).add(f.N.clone().multiplyScalar(r * 0.3 * k));
      b.scale.set(r * 0.9, r * (0.7 + 0.15 * k), r * 0.75);
      g.add(b);
      // creases on the back: half-rings (arc = PI, centred on N) just above the bump
      var back = new THREE.TorusGeometry(r * (1.0 + 0.1 * k), r * 0.055, 6, 24, Math.PI);
      [-0.32, 0, 0.32].forEach(function (s) {
        var t = new THREE.Mesh(back, creaseM);
        t.quaternion.copy(f.q);                      // torus axis (local z) = finger direction
        t.position.copy(p).add(f.D.clone().multiplyScalar(s * r));
        g.add(t);
      });
      // crease on the palm side: a full ring, hidden on the back by the bump
      var t2 = new THREE.Mesh(new THREE.TorusGeometry(r * 1.0, r * 0.06, 6, 28), creaseM);
      t2.quaternion.copy(f.q); t2.position.copy(p); g.add(t2);
    }

    // A finger through points pts: rods between them, balls at the joints,
    // a slight taper on the last bone, a nail at the tip (if nrm is given),
    // and knuckle roughness at the point indices listed in joints.
    function finger(g, pts, r, nrm, joints) {
      var rt = r * 0.86, n = pts.length;
      pts.forEach(function (p, i) {
        var last = i === n - 1;
        g.add(ball(p, last ? rt : r, skin));
        if (i) g.add(rod(pts[i - 1], p, r, skin, last ? rt : r));
      });
      if (!nrm) return;
      nail(g, pts[n - 1], pts[n - 1].clone().sub(pts[n - 2]), nrm, rt);
      (joints || []).forEach(function (i, j) {
        joint(g, pts[i], pts[i + 1].clone().sub(pts[i - 1]), nrm, r, j === joints.length - 1 ? 0.7 : 1);
      });
    }

    // A straight finger from root in direction dir, total length L, split into
    // proximal : middle : distal bones of about 49% : 29% : 22% (human proportions).
    function straight(root, dir, L) {
      var d = dir.clone().normalize();
      return [root, root.clone().add(d.clone().multiplyScalar(0.49 * L)),
              root.clone().add(d.clone().multiplyScalar(0.78 * L)),
              root.clone().add(d.clone().multiplyScalar(L))];
    }

    // One strip of the palm, hinged along the x axis at height hz and tilted by
    // angle th, so the palm cups slightly toward the palm side (+y).
    // r > 0 adds a rounded edge along the strip's outer side.
    function slab(g, hz, h, th, sg, r) {
      var p = new THREE.Group();
      p.position.set(-0.85, 0, hz);
      p.rotation.x = th;
      box(p, [0, 0, sg * h / 2], [1.8, 0.26, h]);
      if (r) {
        p.add(rod(V(-0.9, 0, sg * h), V(0.8, 0, sg * h), r, skin, r * 0.82));
        p.add(ball(V(-0.9, 0, sg * h), r, skin));
      }
      g.add(p);
    }

    // Text label that always faces the camera.
    function sprite(text, color, pos) {
      var c = document.createElement('canvas'); c.width = 256; c.height = 128;
      var x = c.getContext('2d');
      x.font = '500 84px Inter, sans-serif';
      x.fillStyle = '#' + color.toString(16).padStart(6, '0');
      x.textAlign = 'center'; x.textBaseline = 'middle';
      x.fillText(text, 128, 68);
      var s = new THREE.Sprite(new THREE.SpriteMaterial({ map: new THREE.CanvasTexture(c), depthTest: false, transparent: true }));
      s.scale.set(0.8, 0.4, 1); s.position.copy(pos); s.renderOrder = 10;
      return s;
    }

    /* 2d. Axes ------------------------------------------------------- */
    // Solid arrow along +dir with a label, plus a faint thin line along -dir.
    function axis(dir, color, label) {
      var g = new THREE.Group(), m = new THREE.MeshLambertMaterial({ color: color }), L = 2.5;
      g.add(rod(V(0, 0, 0), dir.clone().multiplyScalar(L - 0.3), 0.05, m));
      var cone = new THREE.Mesh(new THREE.ConeGeometry(0.14, 0.34, 20), m);
      cone.position.copy(dir.clone().multiplyScalar(L - 0.17));
      cone.quaternion.setFromUnitVectors(V(0, 1, 0), dir);
      g.add(cone);
      g.add(sprite(label, color, dir.clone().multiplyScalar(L + 0.35)));
      var faint = new THREE.MeshBasicMaterial({ color: color, transparent: true, opacity: 0.3 });
      g.add(rod(V(0, 0, 0), dir.clone().multiplyScalar(-1.9), 0.02, faint));
      return g;
    }
    scene.add(axis(V(1, 0, 0), AXIS_COLOR.x, '+x'));
    var yRight = axis(V(0, 1, 0), AXIS_COLOR.y, '+y');   // right-handed +y
    var yLeft = axis(V(0, -1, 0), AXIS_COLOR.y, '+y');   // left-handed +y (mirror)
    scene.add(yRight, yLeft);
    scene.add(axis(V(0, 0, 1), AXIS_COLOR.z, '+z'));
    scene.add(ball(V(0, 0, 0), 0.08, new THREE.MeshLambertMaterial({ color: 0x444441 })));

    /* 2e. The two hands ---------------------------------------------- */

    // Point rule, right hand. Palm faces +y, index along +x, thumb up +z,
    // the other three fingers bent 90 degrees at the knuckle toward +y.
    // Nail normals: index (0,-1,0) back of hand; folded fingers (1,0,0).
    // Built with the index knuckle at (0,0,0); the inner group is then shifted
    // so the palm centre (-0.85, 0, -0.45) sits at the origin, which puts the
    // thumb right beside the +z axis. The outer group is mirrored for the left hand.
    function handFingers() {
      var g = new THREE.Group();
      // palm: a centre box plus two tilted strips (cupped palm) and seam rods
      box(g, [-0.85, 0, -0.45], [1.8, 0.26, 0.6]);
      slab(g, -0.15, 0.16, -0.38, 1, 0);         // top strip meets the index finger, no edge rod
      slab(g, -0.75, 0.15, 0.38, -1, 0.13);      // bottom strip, rounded little-finger edge
      g.add(rod(V(-1.75, 0, -0.15), V(-0.15, 0, -0.15), 0.13, skin));
      g.add(rod(V(-1.75, 0, -0.75), V(-0.15, 0, -0.75), 0.13, skin));
      blob(g, V(-0.9, 0.12, -0.12), [0.55, 0.17, 0.36]);  // pad at the base of the thumb
      blob(g, V(-1.2, 0.08, -0.85), [0.5, 0.13, 0.28]);   // pad below the little finger

      // index: one straight rod from the wrist through the knuckle to the tip
      var idx = [V(-1.6, 0.03, 0)].concat(straight(V(0, 0.03, 0), V(1, 0, 0), 1.36));
      finger(g, idx, 0.155, V(0, -1, 0), [2, 3]);
      // middle (longest), ring, little (shortest); knuckles on a slight arc
      finger(g, straight(V(0.04, 0.03, -0.33), V(0, 1, 0), 1.5), 0.16, V(1, 0, 0), [1, 2]);
      finger(g, straight(V(0, 0.05, -0.63), V(0, 1, 0), 1.39), 0.15, V(1, 0, 0), [1, 2]);
      finger(g, straight(V(-0.12, 0.07, -0.9), V(0, 1, 0), 0.98), 0.13, V(1, 0, 0), [1, 2]);
      // thumb: TWO straight segments with ONE joint, rising out of the palm nearly
      // along +z and leaning slightly toward the index finger (+x).
      //   [root hidden in the palm, joint, tip]
      finger(g, [V(-0.75, 0.14, -0.05), V(-0.7, 0.14, 0.55), V(-0.66, 0.14, 0.92)],
             0.17, V(-0.6, -0.8, 0), [1]);
      // forearm
      g.add(rod(V(-1.7, 0, -0.45), V(-3.1, 0, -0.45), 0.44, skin, 0.4));

      g.position.set(0.85, 0, 0.45);   // palm centre -> origin
      var outer = new THREE.Group(); outer.add(g);
      return outer;
    }

    // Curl rule, right hand: a fist gripping the z axis. Fingers are torus arcs
    // that start at the palm (-y side) and sweep counterclockwise seen from +z,
    // i.e. from +x toward +y. The inner group is shifted so the palm centre
    // sits at the origin; the outer group is what gets mirrored for the left hand.
    function handCurl() {
      var g = new THREE.Group();
      box(g, [-0.45, -0.74, -0.6], [1.1, 0.3, 1.4]);       // palm
      blob(g, V(-0.55, -0.55, -0.15), [0.4, 0.18, 0.35]);  // thumb pad

      var R0 = 0.58;  // radius the fingers wrap at
      // [height z, finger radius, sweep in units of PI]: index, middle, ring, little
      [[-0.1, 0.16, 1.3], [-0.45, 0.17, 1.42], [-0.8, 0.16, 1.34], [-1.12, 0.135, 1.12]].forEach(function (f) {
        var z = f[0], r = f[1], k = f[2], start = -Math.PI / 2;
        var t = new THREE.Mesh(new THREE.TorusGeometry(R0, r, 14, 40, Math.PI * k), skin);
        t.rotation.z = start; t.position.z = z; g.add(t);
        var at = function (a) { return V(R0 * Math.cos(a), R0 * Math.sin(a), z); };
        var tan = function (a) { return V(-Math.sin(a), Math.cos(a), 0); };   // direction the finger runs
        var out = function (a) { return V(Math.cos(a), Math.sin(a), 0); };    // back of the finger faces outward
        var end = start + Math.PI * k;
        g.add(ball(at(start), r, skin));
        g.add(ball(at(end), r, skin));
        nail(g, at(end), tan(end), out(end), r);
        joint(g, at(start + Math.PI * k * 0.45), tan(start + Math.PI * k * 0.45), out(start + Math.PI * k * 0.45), r, 1);
        joint(g, at(start + Math.PI * k * 0.75), tan(start + Math.PI * k * 0.75), out(start + Math.PI * k * 0.75), r, 0.7);
      });
      // thumb: TWO straight segments with ONE joint, standing nearly along +z on
      // top of the fist, leaning slightly toward the index finger.
      //   [root hidden in the fist, joint, tip]
      finger(g, [V(-0.32, -0.47, 0.0), V(-0.26, -0.41, 0.48), V(-0.22, -0.36, 0.86)],
             0.17, V(-0.5, -0.85, 0), [1]);
      g.add(rod(V(-0.95, -0.74, -0.6), V(-2.7, -0.74, -0.6), 0.44, skin, 0.4));   // forearm

      // purple arrow showing the curl direction (+x toward +y)
      var cm = new THREE.MeshLambertMaterial({ color: CURL_ARROW });
      var A = Math.PI / 2 * 0.85, R = 1.1, Z = 0.6;
      var arc = new THREE.Mesh(new THREE.TorusGeometry(R, 0.045, 8, 40, A), cm);
      arc.position.z = Z; g.add(arc);
      var head = new THREE.Mesh(new THREE.ConeGeometry(0.12, 0.3, 16), cm);
      head.position.set(R * Math.cos(A), R * Math.sin(A), Z);
      head.quaternion.setFromUnitVectors(V(0, 1, 0), V(-Math.sin(A), Math.cos(A), 0));
      g.add(head);

      g.position.set(0.45, 0.74, 0.6);   // move the palm centre (-0.45,-0.74,-0.6) to the origin
      var outer = new THREE.Group(); outer.add(g);
      return outer;
    }

    var hands = { fingers: handFingers(), curl: handCurl() };
    scene.add(hands.fingers, hands.curl);

    /* 2f. State, controls, interaction, render loop ------------------ */
    var state = { mode: opts.mode, hand: opts.hand };
    var az, el, taz, tel;   // current and target camera angles (degrees)

    function markButtons(k, v) {
      root.querySelectorAll('button[data-k="' + k + '"]').forEach(function (b) {
        b.classList.toggle('on', b.dataset.v === v);
      });
    }

    // Push state into the scene: which hand, mirrored or not, which y axis, texts.
    function apply() {
      var left = state.hand === 'left';
      hands.fingers.visible = state.mode === 'fingers';
      hands.curl.visible = state.mode === 'curl';
      // Mirroring in y turns a right hand into a left hand (a reflection, not a rotation).
      hands.fingers.scale.y = hands.curl.scale.y = left ? -1 : 1;
      yRight.visible = !left;
      yLeft.visible = left;
      badge.textContent = left ? 'Left-handed system' : 'Right-handed system';
      badge.classList.toggle('l', left);
      if (cap) cap.textContent = CAPTIONS[state.mode + '-' + state.hand];
      markButtons('mode', state.mode);
      markButtons('hand', state.hand);
    }
    function setMode(m) { if (m === 'fingers' || m === 'curl') { state.mode = m; apply(); } }
    function setHand(h) { if (h === 'right' || h === 'left') { state.hand = h; apply(); } }
    function setView(v) { if (VIEWS[v]) { taz = VIEWS[v][0]; tel = VIEWS[v][1]; markButtons('view', v); } }

    root.querySelectorAll('button[data-k]').forEach(function (b) {
      b.addEventListener('click', function () {
        var k = b.dataset.k, v = b.dataset.v;
        if (k === 'mode') setMode(v); else if (k === 'hand') setHand(v); else setView(v);
      });
    });

    // Drag to orbit: horizontal = azimuth, vertical = elevation (clamped short of the poles).
    var drag = null;
    stage.addEventListener('pointerdown', function (e) {
      drag = [e.clientX, e.clientY]; stage.setPointerCapture(e.pointerId); stage.style.cursor = 'grabbing';
    });
    stage.addEventListener('pointermove', function (e) {
      if (!drag) return;
      taz -= (e.clientX - drag[0]) * 0.5;
      tel = Math.max(-88, Math.min(88, tel + (e.clientY - drag[1]) * 0.5));
      az = taz; el = tel; drag = [e.clientX, e.clientY];
      markButtons('view', null);
    });
    function endDrag() { drag = null; stage.style.cursor = 'grab'; }
    stage.addEventListener('pointerup', endDrag);
    stage.addEventListener('pointercancel', endDrag);

    // Keep the canvas the size of its box; widen the lens on narrow screens.
    function size() {
      var w = stage.clientWidth, h = stage.clientHeight;
      if (!w || !h) return;
      renderer.setSize(w, h);
      camera.aspect = w / h;
      camera.fov = w < 520 ? 42 : 32;
      camera.updateProjectionMatrix();
    }
    var ro = new ResizeObserver(size); ro.observe(stage); size();

    setView(opts.view); az = taz; el = tel;
    apply();

    // Render loop: ease the camera toward the target angles, then draw.
    var still = global.matchMedia && global.matchMedia('(prefers-reduced-motion: reduce)').matches;
    var raf = 0;
    (function loop() {
      var k = still ? 1 : 0.12;
      az += (taz - az) * k; el += (tel - el) * k;
      var r = 11, a = az * Math.PI / 180, b = el * Math.PI / 180;
      camera.position.set(r * Math.cos(b) * Math.cos(a), r * Math.cos(b) * Math.sin(a), r * Math.sin(b));
      camera.lookAt(-0.2, 0.2, 0);
      renderer.render(scene, camera);
      raf = requestAnimationFrame(loop);
    })();

    return {
      setMode: setMode, setHand: setHand, setView: setView, state: state,
      scene: scene, camera: camera, renderer: renderer,
      dispose: function () {
        cancelAnimationFrame(raf); ro.disconnect(); renderer.dispose();
        root.innerHTML = ''; root.classList.remove('rhr');
      }
    };
  }

  global.createRightHandRule = createRightHandRule;
})(typeof window !== 'undefined' ? window : this);
"""

_DOC = """<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Right-hand rule 3D</title>
<style>:root{color-scheme:light dark}body{margin:0;padding:12px;background:transparent;font-family:Inter,system-ui,sans-serif}</style>
</head><body>
<div id="app"></div>
<script src="%(three)s"></script>
<script>%(js)s</script>
<script>{ createRightHandRule(document.getElementById('app'), %(opts)s); }</script>
</body></html>"""


def _check(name, value, allowed):
    if value not in allowed:
        raise ValueError("%s must be one of %s, not %r" % (name, allowed, value))


def to_html(mode="fingers", hand="right", view="iso", height=420,
            controls=True, caption=True):
    """Return a complete, standalone HTML page (str) showing the model.

    mode      "fingers" (point rule) or "curl"
    hand      "right" or "left" (left also flips the y axis: left-handed system)
    view      "iso" (3D), "top" (look down +z) or "front"
    height    height of the 3D stage in pixels
    controls  show the Rule / Hand / View buttons
    caption   show the one-line explanation under the model
    """
    _check("mode", mode, _MODES)
    _check("hand", hand, _HANDS)
    _check("view", view, _VIEWS)
    opts = {"mode": mode, "hand": hand, "view": view, "height": int(height),
            "controls": bool(controls), "caption": bool(caption)}
    return _DOC % {"three": THREE_URL, "js": WIDGET_JS, "opts": _json.dumps(opts)}


def show(mode="fingers", hand="right", view="iso", height=420,
         controls=True, caption=True, frame_height=None):
    """Display the model in the current notebook cell.

    Takes the same options as to_html(). frame_height is the height of the
    notebook iframe in pixels; by default it leaves room for the caption and
    the buttons under the 3D stage.
    """
    from IPython.display import HTML, display
    page = to_html(mode, hand, view, height, controls, caption)
    if frame_height is None:
        frame_height = int(height) + 24 + (80 if caption else 0) + (64 if controls else 0)
    frame = ('<iframe srcdoc="%s" style="width:100%%;height:%dpx;border:0" '
             'title="Right-hand rule 3D model"></iframe>') % (_html.escape(page, quote=True), frame_height)
    display(HTML(frame))


def save(path="right_hand_rule.html", **options):
    """Write the standalone page to path and return the path.

    Accepts the same keyword options as to_html().
    """
    with open(path, "w", encoding="utf-8") as f:
        f.write(to_html(**options))
    return path


if __name__ == "__main__":
    print("wrote", save())
