"""The notes, one block of HTML per syllabus section."""
from diagrams import *
from topicnotes import h, keep, d, eq, ex, table, frac


N41 = "".join([
    keep(h("Weight and centre of gravity"),
         d("Centre of gravity", "the single point at which the whole weight of an object may be taken to act."),
         centre_of_gravity(),
         "<ul><li>Uniform object: the centre of gravity is at its geometric centre (a uniform metre rule: the 50 cm mark).</li>"
         "<li>Non-uniform object: it lies nearer the heavier end.</li>"
         "<li>In every force diagram draw <b>one</b> weight arrow, from the centre of gravity, vertically downwards.</li></ul>"),
    keep(h("Moment of a force"),
         "<p>A force can make an object <b>turn</b> about a point (the pivot). How strong the turning effect is depends on the size of the force and on how far its line of action is from the pivot.</p>",
         d("Moment of a force", "force × perpendicular distance of the line of action of the force from the point."),
         eq("moment = F × d", "unit: N m &nbsp;·&nbsp; direction: clockwise or anticlockwise")),
    keep("<p>When the force is at an angle θ to the object, there are two ways to get the same answer:</p>", moment_two_ways()),
    keep("<ul><li>A force whose line of action passes <b>through</b> the pivot has zero moment.</li>"
         "<li>The largest moment for a given force is when it is at 90° to the lever.</li></ul>",
         ex("a force at an angle", "A 40 N force is applied to a spanner 0.25 m from the centre of a nut, at 60° to the spanner. Find the moment about the nut.",
            ["moment = F L sin θ = 40 × 0.25 × sin 60°", "moment = <b>8.7 N m</b>"])),
    keep(h("Couples and torque"),
         d("Couple", "a pair of forces that are equal in magnitude, opposite in direction and not along the same line; it produces rotation only."),
         couple()),
    keep(d("Torque of a couple", "one of the forces × the perpendicular distance between the lines of action of the two forces."),
         eq("τ = F × s", "F = <b>one</b> force (not the total) &nbsp;·&nbsp; s = perpendicular separation &nbsp;·&nbsp; unit: N m"),
         "<p><b>Why?</b> About the centre, each force has moment F × ½s, both turning the same way: F(½s) + F(½s) = Fs. "
         "The same result is obtained about <b>any</b> point.</p>"),
    keep(table(["", "Moment of a force", "Torque of a couple"],
               [["number of forces", "one", "two (a couple)"],
                ["distance used", "from the pivot to the line of action", "between the two lines of action"],
                ["depends on the pivot chosen?", "yes", "no"],
                ["resultant force", "not zero on its own", "zero"]]),
         ex("steering wheel", "A driver applies two 15 N forces in opposite directions on opposite sides of a wheel of diameter 0.40 m.",
            ["torque = F × s = 15 × 0.40 = <b>6.0 N m</b>"])),
])

N42 = "".join([
    keep(h("Conditions for equilibrium"),
         "<p>An object in equilibrium has no linear acceleration and no angular acceleration (it is at rest, or moving with constant velocity). Two conditions must <b>both</b> be met:</p>",
         '<div class="def"><b>1.</b> The resultant force in any direction is zero.<br><b>2.</b> The resultant moment (torque) about any point is zero.</div>',
         "<p>Zero resultant force alone is not enough: a couple has zero resultant force but still makes an object rotate.</p>"),
    keep(h("Principle of moments"),
         d("Principle of moments", "for a system in (rotational) equilibrium, the sum of the clockwise moments about a point equals the sum of the anticlockwise moments about the same point."),
         seesaw()),
    keep("<p><b>Method for any beam question</b></p>"
         "<ol><li>Draw every force, including the weight of the beam at its centre of gravity and the force at each support or hinge.</li>"
         "<li>Choose the pivot <b>where an unknown force acts</b>, so that its moment is zero and it drops out.</li>"
         "<li>Write: total clockwise moment = total anticlockwise moment.</li>"
         "<li>Use total force up = total force down to find the remaining unknown.</li></ol>",
         ex("metre rule", "A uniform metre rule of weight 1.5 N is pivoted at the 40 cm mark. What weight at the 10 cm mark balances it?",
            ["The rule's weight acts at 50 cm, 10 cm from the pivot; the unknown W is 30 cm from the pivot.",
             "W × 30 = 1.5 × 10 &nbsp;→&nbsp; W = <b>0.50 N</b>",
             "Force of pivot on rule = 1.5 + 0.50 = <b>2.0 N</b> upwards"])),
    keep("<p><b>Two supports</b></p>",
         ex("plank and man", "A uniform 4.0 m plank of weight 200 N rests on supports A (at one end) and B (3.0 m from A). A man of weight 600 N stands 2.5 m from A. Find the two support forces.",
            [two_supports(),
             "Moments about A (removes R<sub>A</sub>): R<sub>B</sub> × 3.0 = 200 × 2.0 + 600 × 2.5 = 1900",
             "R<sub>B</sub> = <b>630 N</b>",
             "Up = down: R<sub>A</sub> = 200 + 600 − 633 = <b>170 N</b>"])),
    keep("<p><b>Hinges and cables</b></p>",
         ex("hinged beam", "A uniform 2.0 m beam of weight 80 N is hinged to a wall and held horizontal by a cable at its far end, at 30° to the beam. Find the tension and the force at the hinge.",
            [hinge_cable(),
             "Moments about the hinge: (T sin 30°) × 2.0 = 80 × 1.0 &nbsp;→&nbsp; T = <b>80 N</b>",
             "Horizontally: H = T cos 30° = 69 N &nbsp;·&nbsp; vertically: V = 80 − T sin 30° = 40 N",
             "Hinge force = √(69² + 40²) = <b>80 N</b> at 30° above the horizontal"])),
    keep(h("Vector triangle for three forces"),
         "<p>If three coplanar forces keep an object in equilibrium, drawing them <b>head to tail</b> gives a <b>closed triangle</b> (no resultant). "
         "Their lines of action also pass through one point (unless all three are parallel).</p>",
         triangle_method()),
    keep(ex("using the triangle above", "A 40 N object on a string is pulled aside by a horizontal force F until the string is at 30° to the vertical.",
            ["tan 30° = F / 40 &nbsp;→&nbsp; F = <b>23 N</b>", "cos 30° = 40 / T &nbsp;→&nbsp; T = <b>46 N</b>"]),
         "<p><b>Scale drawing:</b> choose a scale (e.g. 1 cm = 5 N), draw the fully known force first, add the second from its head at the correct angle, "
         "then close the triangle. Measure the length and angle of the third side. All arrows must follow each other round the triangle.</p>"),
])

N43 = "".join([
    keep(h("Density"),
         d("Density", "mass per unit volume."),
         eq("ρ = " + frac("m", "V"), "unit: kg m⁻³ &nbsp;·&nbsp; 1 g cm⁻³ = 1000 kg m⁻³ &nbsp;·&nbsp; 1 cm³ = 10⁻⁶ m³"),
         table(["substance", "air", "ice", "water", "sea water", "aluminium", "mercury"],
               [["ρ / kg m⁻³", "1.2", "920", "1000", "1030", "2700", "13 600"]])),
    keep(ex("aluminium block", "A block 5.0 cm × 4.0 cm × 2.0 cm has a mass of 0.108 kg.",
            ["V = 0.050 × 0.040 × 0.020 = 4.0 × 10⁻⁵ m³", "ρ = 0.108 / 4.0 × 10⁻⁵ = <b>2700 kg m⁻³</b>"]),
         "<p>Mixtures: density = total mass ÷ total volume (never the simple average of the two densities unless the volumes are equal).</p>"),
    keep(h("Pressure"),
         d("Pressure", "force per unit area, where the force is at right angles (normal) to the area."),
         eq("p = " + frac("F", "A"), "unit: pascal, 1 Pa = 1 N m⁻² &nbsp;·&nbsp; scalar &nbsp;·&nbsp; 1 cm² = 10⁻⁴ m²"),
         ex("standing", "A person of weight 600 N stands on both feet, each of area 150 cm².",
            ["total area = 2 × 150 × 10⁻⁴ = 0.030 m²", "p = 600 / 0.030 = <b>2.0 × 10⁴ Pa</b>"])),
    keep(h("Pressure in a liquid: deriving Δp = ρgΔh"),
         "<p>Start from the two definitions, p = F / A and ρ = m / V, and consider the column of liquid above an area A.</p>",
         column()),
    keep(eq("Δp = ρgΔh", "Δp = difference in pressure between two points &nbsp;·&nbsp; Δh = <b>vertical</b> difference in depth &nbsp;·&nbsp; ρ = density of the fluid"),
         "<ul><li>Pressure increases with depth, density and g.</li>"
         "<li>It does <b>not</b> depend on the shape of the container or the area of its base.</li>"
         "<li>At one depth it acts equally in all directions, and pushes at right angles to any surface.</li>"
         "<li>Total pressure at depth h = atmospheric pressure + ρgh (atmosphere ≈ 1.0 × 10⁵ Pa).</li>"
         "<li>A graph of total pressure against depth is a straight line: gradient = ρg, intercept = atmospheric pressure.</li></ul>",
         vessels()),
    keep(ex("diver", "Find the pressure on a diver 15 m below the surface of the sea (ρ = 1030 kg m⁻³).",
            ["due to water: ρgh = 1030 × 9.81 × 15 = 1.5 × 10⁵ Pa", "total = 1.5 × 10⁵ + 1.0 × 10⁵ = <b>2.5 × 10⁵ Pa</b>"])),
    keep(h("Upthrust"),
         "<p>A fluid pushes on every face of an object in it. The bottom face is <b>deeper</b> than the top face, so the pressure on it is greater. "
         "This <b>difference in hydrostatic pressure</b> gives a resultant force upwards: the <b>upthrust</b>.</p>",
         upthrust_block()),
    keep(d("Archimedes' principle", "the upthrust on an object in a fluid equals the weight of the fluid it displaces."),
         eq("F = ρgV", "ρ = density of the <b>fluid</b> (not of the object) &nbsp;·&nbsp; V = volume of fluid displaced = volume of the object <b>below the surface</b>"),
         "<p>For a fully submerged object, going deeper does not change the upthrust: both pressures rise by the same amount.</p>"),
    keep(h("Floating, sinking and supported objects"), floating(),
         table(["situation", "force equation"],
               [["floating freely", "U = W, so ρ<sub>fluid</sub> V<sub>under</sub> = ρ<sub>object</sub> V<sub>total</sub>"],
                ["hanging from a newton meter, in a liquid", "reading = W − U"],
                ["held down by a string (object less dense than liquid)", "T = U − W"],
                ["moving through a fluid", "also include drag, opposite to the velocity"]])),
    keep("<p>So the fraction of a floating object under the surface = ρ<sub>object</sub> ÷ ρ<sub>fluid</sub>.</p>",
         ex("in water", "A metal block of volume 2.0 × 10⁻³ m³ and weight 50 N hangs from a newton meter, fully under water.",
            ["U = ρgV = 1000 × 9.81 × 2.0 × 10⁻³ = 20 N", "reading = W − U = 50 − 20 = <b>30 N</b>"]),
         ex("floating wood", "Wood of density 600 kg m⁻³ floats in water.",
            ["fraction submerged = 600 / 1000 = <b>0.60</b>, so 60% is below the surface"])),
])

SUMMARY = "".join([
    table(["Quantity / law", "Say it exactly like this", "Equation"], [
        ["centre of gravity", "point at which the whole weight may be taken to act", ""],
        ["moment", "force × perpendicular distance from the point", "Fd"],
        ["couple", "equal, opposite, parallel forces that produce rotation only", ""],
        ["torque of a couple", "one force × perpendicular distance between the forces", "Fs"],
        ["principle of moments", "in equilibrium, sum of clockwise moments about a point = sum of anticlockwise moments about the same point", ""],
        ["equilibrium", "resultant force zero <b>and</b> resultant torque zero", "ΣF = 0, Στ = 0"],
        ["density", "mass per unit volume", "ρ = m / V"],
        ["pressure", "normal force per unit area", "p = F / A"],
        ["hydrostatic pressure", "difference in pressure between two depths", "Δp = ρgΔh"],
        ["upthrust", "due to the difference in pressure between bottom and top; equals weight of fluid displaced", "F = ρgV"],
    ]),
    "<ul><li>Weight W = mg with g = 9.81 m s⁻².</li><li>Convert cm, cm², cm³ and g to SI units before substituting.</li>"
    "<li>Distances in moments are <b>perpendicular</b> distances.</li><li>Include the weight of a beam whenever it is given.</li>"
    "<li>In Δp = ρgΔh use the vertical depth; in F = ρgV use the fluid's density.</li></ul>",
])
