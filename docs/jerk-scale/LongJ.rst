Longitudinal Jerk (LongJ)
=========================

Description
-----------

Jerk is the rate of change in acceleration, and thus quantifies over the abruptness of a maneuver.
For the longitudinal direction, the measure can simply be formulated as

.. math::
		\mathit{LongJ}(A_1,t) = j_{1,\mathit{long}}(t).

One of the main applications of the measure is the assessment of driving states.
Using the jerk, it is possible to discern different classes of driving styles, e.g. comfortable, angry, anxious, and risky modes [Bellem2018]_ [Feng2017]_.
Ambros et al. derived an indicator using the longitudinal jerk for the safety of a horizontal curve [Ambros2019]_.
Another important application area are trains and buses, where for standing passengers, the jerk enables an analysis of their reaction capabilities on the maneuver, e.g. during a change of tracks of a train [Powell2015]_.

LongJ can, for example, be utilized in the design of an ACC [ISO15622]_ function.
For the lateral direction, refer to the :doc:`Lateral Jerk (LatJ)</jerk-scale/LatJ>`. 

Properties
----------

Run-time capability
~~~~~~~~~~~~~~~~~~~

Yes

Target values
~~~~~~~~~~~~~

1.29 g/s (reference driver) [UNECE157]_, 1.42 g/s (AEB) [UNECE157]_, as maximum jerk difference during a braking maneuver: 1.0 g/s (critical braking) [Bagdadi2013b]_ and 1.5 g/s (serious conflicts) [Bagdadi2013c]_, upper bounds for the negative jerk of an ACC, as average over 1 s [ISO15622]_: 5 m/s³ (below 5 m/s) and 2.5 m/s³ (above 20 m/s)

Subject type
~~~~~~~~~~~~

Road vehicles (automated and human)

Scenario type
~~~~~~~~~~~~~

Any involving a rapid braking or kickdown maneuver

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

Low for run-time applications, as jerk makes criticality only measurable on reaction, but potentially high for a-posteriori analysis under the assumption of drivers reacting to critical events [Bagdadi2013]_. As of 2018, a review found no validation studies for deceleration-based indicators, including jerk [Johnsson2018]_, but individual studies provide some evidence. In naturalistic driving data, the maximum jerk difference during braking reached 1.0 g/s in 86 % of manually identified near-crashes with evasive braking, but uncritical situations were not examined [Bagdadi2013b]_. For motorcycle conflicts at an intersection, jerk-based indicators agreed better with an expert-based severity ranking than the TTC [Tageldin2015]_.

Sensitivity
~~~~~~~~~~~

High, since critical situations either require the driver to react abruptly, or the jerk will be high during the collision itself

Specificity
~~~~~~~~~~~

Low, as critical situations can happen without longitudinal acceleration of the actors

Prediction model
~~~~~~~~~~~~~~~~

None, since instantaneous
