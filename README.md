# RegBot · Position and balance control

[![Automated checks](https://github.com/DoubelKiller/regbot-control-systems/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/DoubelKiller/regbot-control-systems/actions/workflows/ci.yml) · [Engineering portfolio](https://github.com/DoubelKiller)

**Eduard Lych · DTU 34721 · Linear Control Design 1**  
System identification · MATLAB / Simulink · Hardware trials · Python

How does a controller that stops a robot at a target change when the same wheels must also keep it upright? These two laboratory projects connect motor measurements, simulation and floor tests.

| [Balancing through turns](balance/) | [Stopping at half a metre](position/) |
| --- | --- |
| [![Measured path through four turns](balance/assets/square.png)](balance/) | [![The measured position lags behind both simulated responses](position/assets/position-test.png)](position/) |
| Four feedback loops coordinate wheel speed, tilt, forward speed and position. In a separate straight run the robot reached **1.98 m** on a **2.00 m** command before returning. | The wheels were identified off the floor. Under load the robot approached the target more slowly than predicted. The [replay](position/replay.py) isolates the effect of moving the lead filter. |

## Why the filter matters

Moving the lead filter into feedback leaves the loop gain unchanged. A sudden change in target position then reaches the controller without passing through the lead filter. With the same linear model and a **0.50 m** step, that decision traded speed for less overshoot.

| Simulated response | Forward path | Feedback path |
| --- | ---: | ---: |
| Peak position | 0.5463 m | 0.5285 m |
| Time to peak | 1.488 s | 2.466 s |

The recorded trace in the plot is a separate floor test. The two peaks above come from a numerical reconstruction using the printed controller coefficients.

## Reproduce the calculations

Use Python 3 and Make. No robot, extra packages or MATLAB licence are needed.

```sh
make check
python3 position/replay.py --csv > response.csv
```

[Regression tests](test_models.py) check the wheel and tilt settings, crossover, phase margin and step responses. They also halve the simulation step to check numerical convergence. The [balance calculations](balance/check_design.py) show why the two published outer-loop time constants require a hardware configuration to resolve.

## Source and scope

The laboratory work, measured plots and controller designs come from the DTU team reports credited in [balance](balance/) and [position](position/). The Python checks were written for the portfolio. They reconstruct selected design calculations from the reports. The raw robot logs and original Simulink projects are outside this repository.
