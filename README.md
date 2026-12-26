# coast-propellant-budget

A compact mass-fraction calculation for an ideal impulsive Δv requirement and a specified effective exhaust velocity.

## How it works

It returns 1 − exp(−Δv/ve), the fraction of initial mass that must be propellant under the ideal rocket equation. Inputs are Δv and exhaust velocity in metres per second.

## Try it

From the repository root in PowerShell:

```powershell
$env:PYTHONPATH = "src"
py -m coast_propellant_budget "{"delta_v_m_s":1000,"exhaust_velocity_m_s":3000}"
```

The example is a reference calculation, not a measurement. The public function can also be imported directly from the package shown in `src/`.

## Check the code

```powershell
py -m unittest discover -s tests -v
```

The tests cover reference values and input checks. They are useful regression checks, not evidence that every physical condition or input range has been validated.

## Scope and limitations

The output is a fraction, not kilograms. It omits tankage, residuals, engine limits, gravity/drag losses, and mission reserves; a real mass budget must include those terms.

## Development note

AI assistance contributed to parts of the implementation, tests, and documentation. This is an experimental educational project; review the code and assumptions before relying on it. The repository license is in [LICENSE](LICENSE).
