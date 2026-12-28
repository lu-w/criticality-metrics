Distance of Closest Encounter (DCE)
===================================

Description
-----------

The DCE is the minimal distance that two actors :math:`A_1` and :math:`A_2` are predicted to have from time :math:`t` on [Eggert2014]_, i.e.

.. math::
		\mathit{DCE}(A_1,A_2,t) = \min_{\tilde{t} \ge 0} d(p_1(t+\tilde{t}),p_2(t+\tilde{t}))\,.

The time until this distance is reached is given by the :doc:`Time To Closest Encounter (TTCE)</time-scale/TTCE>`, which also describes how both metrics can be combined.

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

Road vehicles (automated and human)

Scenario type
~~~~~~~~~~~~~

Any scenario

Inputs
~~~~~~

Static/dynamic objects and their state (pose, shape, etc.) at time t

Output scale
~~~~~~~~~~~~

:math:`[0,\infty)`, distance (m), ratio scale

Reliability
~~~~~~~~~~~

No evidence, potentially medium, as often, changes in criticality will not be reflected in a change in spatial proximity, e.g. reductions of velocity

Validity
~~~~~~~~

No evidence, potentially medium, as the interpretation of the spatial proximity depends on other factors such as angles, velocities, and relative positioning

Sensitivity
~~~~~~~~~~~

No evidence, potentially high, as many critical scenes exhibit a spatially close encounter

Specificity
~~~~~~~~~~~

No evidence, potentially low, as not all close encounters, specifically in unstructured or urban settings at low velocities, are directly critical

Prediction model
~~~~~~~~~~~~~~~~

Time window
^^^^^^^^^^^
Unbound, but usefulness depends on DMM

Time mode
^^^^^^^^^
Linear time
