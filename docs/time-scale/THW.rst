Time Headway (THW)
==================

Description
-----------

The THW metric calculates the time until actor :math:`A_1` reaches the position of a lead vehicle :math:`A_2` [Jansson2005]_ [Junietz2018a]_.

.. math::
		\mathit{THW}(A_1,A_2,t) = \min \{ \tilde{t} \ge 0 \,\mid\, p_1(t+\tilde{t}) = p_2(t) \}\,.

Intuitively, it is the time that actor :math:`A_1` has left to react if the lead vehicle :math:`A_2` came to an immediate standstill at its current position, i.e., without braking and without covering any further distance.

The corresponding distance is given by the :doc:`Headway (HW)</distance-scale/HW>` metric.


Properties
----------

Run-time capability
~~~~~~~~~~~~~~~~~~~

Yes

Target values
~~~~~~~~~~~~~

2 s [UNECE157]_ (upper limit for danger in the driver model for Automated Lane Keeping Systems (ALKS), cut-out and deceleration scenarios), 1.0 s at 7.2 km/h to 1.6 s at 60 km/h [UNECE157]_ (minimum time gap for ALKS in cars and vans)

The THW, and HW in one example, are used by regulatory bodies in several countries to express driving recommendations and as a threshold for fines [Junietz2018a]_.

======= =========== ===================
Country Recommended Threshold for fines
======= =========== ===================
Germany 1.8 s       0.9 s
Sweden  3 s         1 s
Austria 2 s         0.4 s
======= =========== ===================

Subject type
~~~~~~~~~~~~

Road vehicles (automated and human)

Scenario type
~~~~~~~~~~~~~

Car following scenarios

Inputs
~~~~~~

Static/dynamic objects and their state (pose, shape, etc.) at time t

Output scale
~~~~~~~~~~~~

:math:`(0,\infty]`, time (s), ratio scale

Reliability
~~~~~~~~~~~

Medium, comparable to HW with additional consideration of velocity

Validity
~~~~~~~~

Medium, comparable to HW with additional consideration of velocity. The THW is a special case of the PET, where the CA is the current position of the back of the lead vehicle. Under constant velocity, it equals the TTC for a standing lead vehicle and is thus a partial worst-case TTC [Westhofen2026]_. A further indication of its validity is its use in legislation for imposing fines [Vogel2003]_ [Luettner2025]_. The perceived criticality of a given THW depends on the velocity [Tscharn2018]_.

Sensitivity
~~~~~~~~~~~

High, indicated by its use in legislation [Junietz2018a]_, also considers velocity compared to HW; potentially higher than TTC, as it is a partial worst-case TTC [Westhofen2026]_

Specificity
~~~~~~~~~~~

Low, as comparable to HW, but additional consideration of velocity

Prediction model
~~~~~~~~~~~~~~~~

Time window
^^^^^^^^^^^
Unbound, but usefulness depends on DMM

Time mode
^^^^^^^^^
Linear time
