Time To Brake (TTB)
===================

Description
-----------

The TTB is the :doc:`TTM<TTM>` for the maneuver 'brake'.
For the maneuver model, refer to the original sources [Hillenbrand2006]_ [Mages2009]_ [Tamke2011]_.

Properties
----------

Run-time capability
~~~~~~~~~~~~~~~~~~~

Yes

Target values
~~~~~~~~~~~~~

0.4 s [Tamke2011]_ (selection of a minimal risk maneuver in an exemplary situation), 0.6 s [Junietz2018a]_ (observed as critical by human subjects), 1 s [Junietz2018a]_ [Huber2020]_ (threshold for critical)

Subject type
~~~~~~~~~~~~

Optimal for road vehicles (automated and human), sub-optimal for VRUs

Scenario type
~~~~~~~~~~~~~

Overlapping predicted trajectories for a significant time span in the scenario

Inputs
~~~~~~

Static/dynamic objects and their state (pose, shape, etc.) at time t, MM for maneuver 'brake'

Output scale
~~~~~~~~~~~~

:math:`\{-\infty\} \cup [0, \infty]`, time (s), ratio scale

Reliability
~~~~~~~~~~~

High, under the assumption that collisions can be reliably predicted

Validity
~~~~~~~~

To the best of our knowledge, no validation studies exist [Westhofen2026]_. Potentially high for two-actor scenes, medium for more actors when TTB is evaluated under a fixed perspective, but can be increased by aggregating over all actors as at least for one of them, the TTB will be valid. Braking is a natural emergency reaction of humans; for AVs, maneuvers besides braking should be considered for an increased validity [Adams1994]_ [Westhofen2026]_

Sensitivity
~~~~~~~~~~~

High, but depends on the DMM: if no collisions are predicted for critical scenarios, sensitivity is reduced

Specificity
~~~~~~~~~~~

High for humans, as braking is a key choice in human reaction [Adams1994]_; medium for AVs as non-braking maneuvers can often avoid a critical situation, even if TTB :math:`\leq0` [Adams1994]_

Prediction model
~~~~~~~~~~~~~~~~

Time window
^^^^^^^^^^^
Unbound, but usefulness depends on DMM

Time mode
^^^^^^^^^
Linear time
