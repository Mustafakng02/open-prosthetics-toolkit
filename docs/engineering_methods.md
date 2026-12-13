Engineering Methods and Mathematical Documentation

1. Joint Moment

The joint moment is calculated using the applied force and its perpendicular moment arm.

Equation:

M = F × d

Where:

- M: Joint moment (N·m)
- F: Applied force (N)
- d: Perpendicular moment arm (m)

Assumption: The input distance represents the perpendicular distance from the joint axis to the force line of action.

2. Resultant Force

The resultant force is calculated from two perpendicular force components.

Equations:

FR = √(Fx² + Fy²)

θ = atan2(Fy, Fx)

Where:

- Fx: Horizontal force component (N)
- Fy: Vertical force component (N)
- FR: Resultant force magnitude (N)
- θ: Direction measured from the positive X-axis.

3. Mechanical Pressure

Average mechanical pressure is calculated as:

P = F / A

Where:

- P: Average pressure (Pa)
- F: Applied normal force (N)
- A: Contact area (m²)

Assumption: The calculation represents average pressure over the specified contact area, not local pressure distribution.

4. One-Dimensional Center of Pressure

CoP = Σ(Fi × xi) / ΣFi

Where:

- Fi: Vertical force at measurement point i (N)
- xi: Position of measurement point i (m)

5. Two-Dimensional Center of Pressure

CoP_x = Σ(Fi × xi) / ΣFi

CoP_y = Σ(Fi × yi) / ΣFi

Where:

- xi and yi: Coordinates of measurement point i (m)
- Fi: Vertical force at measurement point i (N)

Assumptions:

- Forces are parallel and vertical.
- All coordinates use the same reference frame.
- The total vertical force is non-zero.

6. General Limitations

These functions provide simplified engineering calculations.

They do not replace:

- Clinical assessment.
- Patient-specific biomechanical evaluation.
- Experimental validation.
- Advanced plantar pressure measurement systems.

All calculations require consistent SI units.
