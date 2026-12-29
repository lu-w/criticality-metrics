Time To Collision (TTC)
=======================

Description
-----------

For two actors :math:`A_1`, :math:`A_2` at time :math:`t`, the TTC metric returns the minimal time until :math:`A_1` and :math:`A_2` collide using an underlying one-track prediction model for both actors, 
or infinity if the predicted trajectories do not intersect.
It is defined [Hayward1972]_ [Tamke2011]_ by

.. math::
		\mathit{TTC}(A_1,A_2,t)  = \min \; (\{ \tilde{t} \ge 0 \,\mid\,  d(p_1(t+ \tilde{t}), p_2(t+ \tilde{t})) = 0 \} \cup \{ \infty \}).

A variety of the TTC, called Modified Time To Collision (MTTC), is extended under the name of Crash Index (CrI), where it is multiplied with a velocity-based severity estimate [Ozbay2008]_.


For car following scenarios and from the point of view of a distinguished actor, the TTC delivers a quality estimate on the temporal proximity to a collision that is induced by a maneuver of an actors, e.g. by a braking maneuvers of a lead vehicle. 
Its validity is however greatly reduced for most DMMs within intersection scenarios as well as, if not meaningfully aggregated over actors, in multi actor scenes.
Furthermore, the resulting time still needs to be interpreted w.r.t. the abilities and environment of :math:`A_1`, either by using appropriate target values or composed metrics such as TTM. 


.. _time-to-accident:

One possible aggregate of the TTC to the scenario level is the Time To Accident (TTA) metric which is defined as
 
.. math::
	\mathit{TTA}(A_1, A_2) = \mathit{TTC}(A_1, A_2, t_{\mathit{evasive}})

with :math:`t_{\mathit{evasive}}` being the first time where an evasive maneuver is performed [Johnsson2018]_.
Such aggregations over time can increase the TTC's validity when used for a retrospective assessment. 
Further information is given when discussing the other two time aggregates of TTC in this work, TET and TIT.

Properties
----------

Run-time capability
~~~~~~~~~~~~~~~~~~~

Yes

Target values
~~~~~~~~~~~~~

1 s [Hayward1972]_ [Huber2020]_, 1.5 s, [Sacchi2016]_, [ElBasyouny2013]_, 3 s [Autey2012]_ (all data separation), 1.22 s [Junietz2018a]_ (threshold for critical), 2 s [UNECE157]_ (upper limit for danger in the driver model for Automated Lane Keeping Systems (ALKS), cut-in scenario), 3 to 4 s [Johnsson2021b]_ (bicyclists and turning motor vehicles at signalized intersections), 4.5 s [Lu2021]_ (separation of two severity groups, low precision)

The values of 3 to 4 s are considerably higher than the common values of 0.5 to 1.5 s, as they serve a different purpose. They were used to count interactions and compare the risk between intersections in three countries, not to identify a single critical situation. In this study, lower target values selected only few events, e.g. at most 12 per day and intersection for a TTC below 2 s, and correlated less with the expected number of crashes [Johnsson2021b]_.

Subject type
~~~~~~~~~~~~

Optimal for road vehicles (automated and human), sub-optimal for VRUs

Scenario type
~~~~~~~~~~~~~

Overlapping predicted trajectories for a significant time span in the scenario

Inputs
~~~~~~

Static/dynamic objects and their state (pose, shape, etc.) at time t

Output scale
~~~~~~~~~~~~

:math:`[0,\infty]`, time (s), ratio scale

Reliability
~~~~~~~~~~~

Highly depending on the reliability of the predicted collision, for most DMMs reliability is reduced [Allen1978]_

Validity
~~~~~~~~

Medium, depending on the length of time interval with collision prediction in the scenario, as well as the validity of the DMM [StAubin2015]_. The more distant the predicted collision, the lower the chance of a valid assessment [Westhofen2026]_. Several validation studies exist [Johnsson2018]_:

- Car following: adequately represents temporal and spatial collision characteristics along highway segments [Ozbay2008]_. On naturalistic driving data [Dingus2006]_, critical scenarios were separated into two severity groups. The target value that minimizes false positives and maximizes true positives was 4.5 s. With this value, the TTC detected all 28 high-risk events, but also classified 50 of the 57 low-risk events as high-risk, resulting in a precision of only 35.9 % [Lu2021]_.
- Intersections: validity can be reduced, as collisions are less likely to be predicted [Westhofen2022]_. The TTC can still be used for predicting collision frequencies [ElBasyouny2013]_ and agrees with a literature-based safety ranking of intersections with bicycle infrastructure, but only for target values of 3 s and 4 s [Johnsson2021]_. For bicyclists and turning motor vehicles at nine signalized intersections in Scandinavia, the share of interactions with a TTC below 3 to 4 s led to the same safety ranking of the three countries as a crash model. At single intersections, however, the TTC did not predict the expected number of crashes better than the mere number of interactions (:math:`R^2` of 0.58 for 3 s and 0.64 for 4 s, compared to 0.73) [Johnsson2021b]_. In simulated left-turn scenarios, only 6 out of 18 cases were identified correctly [Wang2014]_. It was not suited to reproduce an expert-based severity ranking of motorcycle conflicts at an intersection [Tageldin2015]_.

Sensitivity
~~~~~~~~~~~

Medium, as, due to the linear-time DMM, critical scenes may not have a predicted collision in the DMM [Allen1978]_

Specificity
~~~~~~~~~~~

High, as, due to the linear-time  DMM, only few uncritical situations have a predicted collision in the DMM [Zheng2019]_

Prediction model
~~~~~~~~~~~~~~~~

Time window
^^^^^^^^^^^

Unbound, but usefulness depends on DMM

Time mode
^^^^^^^^^

Linear time
