Lateral Jerk (LatJ)
===================

Description
-----------

LatJ is the lateral component of the jerk, i.e. the rate of change in lateral acceleration:

.. math::
		\mathit{LatJ}(A_1,t) = j_{1,\mathit{lat}}(t).

It is used for functions dealing with steering maneuvers, e.g. an LKAS [ISO11270]_.
For a general description of the jerk and its applications, refer to the :doc:`Longitudinal Jerk (LongJ)</jerk-scale/LongJ>`.

Properties
----------

Run-time capability
~~~~~~~~~~~~~~~~~~~

Yes

Target values
~~~~~~~~~~~~~

0.1 g/s (curve safety) [Ambros2019]_, 0.5 g/s [UNECE79]_, 5 m/s³ as moving average over 0.5 s (LKAS) [ISO11270]_, other upper bounds exist [ISO22179]_

Subject type
~~~~~~~~~~~~

Road vehicles (automated and human)

Scenario type
~~~~~~~~~~~~~

Any involving a rapid steering maneuver, e.g. curve driving, evasion maneuver

Inputs
~~~~~~

Jerk :math:`j_i` at time t

Output scale
~~~~~~~~~~~~

:math:`(-\infty,\infty)`, jerk (g/s or m/s³), ratio scale

Reliability
~~~~~~~~~~~

High, as jerk outcome is often in accordance with a change in criticality [Bagdadi2013]_

Validity
~~~~~~~~

Low for run-time applications, as jerk makes criticality only measurable on reaction, but potentially high for a-posteriori analysis under the assumption of drivers reacting to critical events [Bagdadi2013]_; for validation studies on jerk, see :doc:`LongJ</jerk-scale/LongJ>`

Sensitivity
~~~~~~~~~~~

High, since critical situations either require the driver to react abruptly, or the jerk will be high during the collision itself

Specificity
~~~~~~~~~~~

Low, as critical situations can happen without lateral acceleration of the actors

Prediction model
~~~~~~~~~~~~~~~~

None, since instantaneous
