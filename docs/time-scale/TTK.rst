Time To Kickdown (TTK)
======================

Description
-----------

The TTK is the :doc:`TTM<TTM>` for the maneuver 'kickdown'.
For the maneuver model, refer to the original sources [Hillenbrand2006]_ [Tamke2011]_.

Properties
----------

Run-time capability
~~~~~~~~~~~~~~~~~~~

Yes

Target values
~~~~~~~~~~~~~

None found

Subject type
~~~~~~~~~~~~

Optimal for road vehicles (automated and human), sub-optimal for VRUs

Scenario type
~~~~~~~~~~~~~

Overlapping predicted trajectories for a significant time span in the scenario

Inputs
~~~~~~

Static/dynamic objects and their state (pose, shape, etc.) at time t, MM for maneuver 'kickdown'

Output scale
~~~~~~~~~~~~

:math:`\{-\infty\} \cup [0,\infty]`, time (s), ratio scale

Reliability
~~~~~~~~~~~

No evidence, potentially high, under the assumption that collisions can be reliably predicted

Validity
~~~~~~~~

No evidence, potentially high if used in combination with other criticality metrics, unclear if used exclusively

Sensitivity
~~~~~~~~~~~

No evidence, potentially medium, due to kickdown not always being an actually realizable maneuver, thus high TTK values can be measured in effectively critical scenarios

Specificity
~~~~~~~~~~~

No evidence, potentially medium, as potentially other feasible threat mitigation maneuvers exist (e.g. braking) even for scenes where TTK :math:`\leq 0`

Prediction model
~~~~~~~~~~~~~~~~

Time window
^^^^^^^^^^^
Unbound, but usefulness depends on DMM

Time mode
^^^^^^^^^
Linear time
