.. title:: Criticality Metrics

==========================================
Criticality Metrics for Automated Vehicles
==========================================

Introduction
~~~~~~~~~~~~

This page is supplementary material to the publication [Westhofen2022]_ and provides descriptions and evaluations of criticality metrics for automated vehicles.

The descriptions and assessments arose from a systematic suitability analysis, which is described in detail in the reference.
It considers multiple properties that were deemed relevant for a broad albeit abstract set of applications the authors have observed criticality metrics being used in.
Among others, we consider the metrics' target values, scenario types, specificities, and sensitivities.
The :ref:`properties <property-definitions>` are briefly defined below.

.. note::
  Please note that when applying one or multiple of the described metrics in a practical, concrete setting, a detailed analysis of the specific application at hand is mandatory.

.. admonition:: Use of AI-based tools

  The original content of this website was created manually and curated extensively by the authors, without any involvement of AI-based tools.
  AI-based tools are used for maintaining the website, but every change is manually verified by one of the authors.

Abbreviations
~~~~~~~~~~~~~

For describing the criticality metrics, we use several abbreviations:

============  ==============================
Abbreviation  Meaning
============  ==============================
AV            Automated Vehicle
VRU           Vulnerable Road User
ODD			  Operational Design Domain
ACC           Adaptive Cruise Control
AEB           Automated Emergency Braking
LKAS          Lane Keeping Assistance System
DMM           Dynamic Motion Model
MM            Maneuver Model
CA            Conflict Area
TT            Two Track
OT            One Track
============  ==============================

Details on the prediction models, including DMMs and one and two track models, are given in Section 5.1 of [Westhofen2022]_.

Metric Acronyms
~~~~~~~~~~~~~~~

The following metrics are described on this website, either on their own page or as a variant on the page of a related metric:

.. list-table::
  :header-rows: 1
  :widths: 20 80

  * - Acronym
    - Metric
  * - ACI
    - :doc:`Aggregated Crash Index </index-scale/ACI>`
  * - AGS
    - :doc:`Accepted Gap Size </distance-scale/AGS>`
  * - AM
    - :doc:`Accident Metric </index-scale/AM>`
  * - :math:`{a}_{\mathit{lat,req}}`
    - :doc:`Required Lateral Acceleration </acceleration-scale/alatreq>`
  * - :math:`{a}_{\mathit{long,req}}`
    - :doc:`Required Longitudinal Acceleration </acceleration-scale/alongreq>`
  * - :math:`{a}_{\mathit{req}}`
    - :doc:`Required Acceleration </acceleration-scale/areq>`
  * - :math:`{a}_{\mathit{req,cond}}`
    - :doc:`Conditional Required Acceleration </acceleration-scale/areq>`
  * - BTN
    - :doc:`Brake Threat Number </index-scale/BTN>`
  * - CI
    - :doc:`Conflict Index </index-scale/CI>`
  * - CPI
    - :doc:`Crash Potential Index </index-scale/CPI>`
  * - CrI
    - :doc:`Crash Index </time-scale/TTC>`
  * - CS
    - :doc:`Conflict Severity </velocity-scale/CS>`
  * - DCE
    - :doc:`Distance of Closest Encounter </distance-scale/DCE>`
  * - :math:`\Delta v`
    - :doc:`Delta-v </velocity-scale/DeltaV>`
  * - DSSM
    - :doc:`Deceleration-based Surrogate Safety Measure </index-scale/BTN>`
  * - DST
    - :doc:`Deceleration to Safety Time </acceleration-scale/DST>`
  * - ET
    - :doc:`Encroachment Time </time-scale/ET>`
  * - GT
    - :doc:`Gap Time </time-scale/PET>`
  * - HW
    - :doc:`Headway </distance-scale/HW>`
  * - IAPE
    - :doc:`Initially Attempted Post Encroachment Time </time-scale/PET>`
  * - LatJ
    - :doc:`Lateral Jerk </jerk-scale/LatJ>`
  * - LongJ
    - :doc:`Longitudinal Jerk </jerk-scale/LongJ>`
  * - MTTC
    - :doc:`Modified Time To Collision </time-scale/TTC>`
  * - P-MC
    - :doc:`Collision Probability via Monte Carlo </probability-scale/P-MC>`
  * - P-SMH
    - :doc:`Collision Probability via Scoring Multiple Hypotheses </probability-scale/P-SMH>`
  * - P-SRS
    - :doc:`Collision Probability via Stochastic Reachable Sets </probability-scale/P-SRS>`
  * - PET
    - :doc:`Post Encroachment Time </time-scale/PET>`
  * - PF
    - :doc:`Potential Functions as Superposition of Scoring Functions </potential-scale/PF>`
  * - PICUD
    - :doc:`Potential Index for Collision with Urgent Deceleration </index-scale/RSS-DS>`
  * - PrET
    - :doc:`Predictive Encroachment Time </time-scale/PrET>`
  * - PRI
    - :doc:`Pedestrian Risk Index </index-scale/PRI>`
  * - PSD
    - :doc:`Proportion of Stopping Distance </distance-scale/PSD>`
  * - PTTC
    - :doc:`Potential Time To Collision </time-scale/PTTC>`
  * - RSS-DS
    - :doc:`Responsibility Sensitive Safety Dangerous Situation </index-scale/RSS-DS>`
  * - SDI
    - :doc:`Stopping Distance Index </index-scale/RSS-DS>`
  * - SOI
    - :doc:`Space Occupancy Index </index-scale/SOI>`
  * - SP
    - :doc:`Safety Potential </potential-scale/SP>`
  * - SPrET
    - :doc:`Scaled Predictive Encroachment Time </time-scale/PrET>`
  * - STN
    - :doc:`Steer Threat Number </index-scale/STN>`
  * - TA
    - :doc:`Time Advantage </time-scale/PrET>`
  * - TCI
    - :doc:`Trajectory Criticality Index </index-scale/TCI>`
  * - TET
    - :doc:`Time Exposed TTC </time-scale/TET>`
  * - THW
    - :doc:`Time Headway </time-scale/THW>`
  * - TIT
    - :doc:`Time Integrated TTC </time-scale/TIT>`
  * - TTA
    - :doc:`Time To Accident </time-scale/TTC>`
  * - TTB
    - :doc:`Time To Brake </time-scale/TTB>`
  * - TTC
    - :doc:`Time To Collision </time-scale/TTC>`
  * - TTCE
    - :doc:`Time To Closest Encounter </time-scale/TTCE>`
  * - TTK
    - :doc:`Time To Kickdown </time-scale/TTK>`
  * - TTM
    - :doc:`Time To Maneuver </time-scale/TTM>`
  * - TTO
    - :doc:`Time To Object </time-scale/TTZ>`
  * - TTR
    - :doc:`Time To React </time-scale/TTR>`
  * - TTS
    - :doc:`Time To Steer </time-scale/TTS>`
  * - TTZ
    - :doc:`Time To Zebra </time-scale/TTZ>`
  * - WTTC
    - :doc:`Worst Time To Collision </time-scale/WTTC>`

Symbols
~~~~~~~

Within formulae, we use the following symbols:

====================================  ===================================================================================================
Symbol                                Meaning
====================================  ===================================================================================================
:math:`A_i`                           actor :math:`i`
:math:`\mathcal{A}`                   set of all actors in a scene or scenario
:math:`t_0`                           starting time of a scenario
:math:`t_e`                           ending time of a scenario
:math:`t`                             a point in time
:math:`t_H`                           a time horizon
:math:`p_O(t)`                        position of object :math:`O` at time :math:`t`
:math:`p_i(t)`                        position of actor :math:`i` at time :math:`t`
:math:`p_{i,m}(t,t')`                 position of actor :math:`i` at time :math:`t` when conducting maneuver :math:`m` at time :math:`t'`
:math:`d(p_1(t),p_2(t))`              euclidean distance of :math:`p_1(t)` and :math:`p_2(t)`
:math:`\dot{d}(p_1(t),p_2(t))`        derivative of euclidean distance :math:`d`
:math:`v_i(t)`                        velocity of actor :math:`i` at time :math:`t`
:math:`a_i(t)`                        acceleration of actor :math:`i` at time :math:`t`
:math:`a_{i,\mathit{min}}(t)`         minimal available acceleration of actor :math:`i` at time :math:`t`
:math:`a_{i,\mathit{max}}(t)`         maximal available acceleration of actor :math:`i` at time :math:`t`
:math:`j_i(t)`                        jerk of actor :math:`i` at time :math:`t`
:math:`\nu_\mathit{long}`             longitudinal component of a vector :math:`\nu`
:math:`\nu_\mathit{lat}`              lateral component of a vector :math:`\nu`
:math:`u_i(t)`                        control inputs of actor :math:`i` at time :math:`t`
:math:`\beta_i(t)`                    sideslip angle of actor :math:`i` at time :math:`t`
:math:`\psi_i(t)`                     yaw angle of actor :math:`i` at time :math:`t`
:math:`\omega_i(t)`                   yaw rate of actor :math:`i` at time :math:`t`
:math:`F_{idxy}`                      tire forces of actor :math:`i` with direction :math:`d` for tire :math:`(x,y)`
:math:`c_{i\alpha f}`                 front tire cornering stiffness of actor :math:`i`
:math:`c_{i\alpha r}`                 rear tire cornering stiffness of actor :math:`i`
:math:`l_{if}`                        distance from front axle to center of gravity of actor :math:`i`
:math:`l_{ir}`                        distance from rear axle to center of gravity of actor :math:`i`
:math:`L`                             distance from front to rear axle
:math:`m_i`                           mass of actor :math:`i`
:math:`I_{iz}`                        moment of inertia of actor :math:`i`
:math:`\delta_{if}`                   front steering angle at the tires of actor :math:`i`
:math:`\tau`                          target value
:math:`\|\cdot\|_2`                   the euclidean norm
:math:`\nu_{\mathit{long}}`           longitudinal component of a vector :math:`\nu`
:math:`\nu_{\mathit{lat}}`            lateral component of a vector :math:`\nu`
====================================  ===================================================================================================

.. _property-definitions:

Property Definitions
~~~~~~~~~~~~~~~~~~~~

Each metric is assessed with respect to the following properties, which are defined in detail in Section 4.1 of [Westhofen2022]_:

.. list-table::
  :header-rows: 1
  :widths: 20 80

  * - Property
    - Definition
  * - Run-time capability
    - Whether the metric can be computed online, i.e. during the run-time of the application.
  * - Target values
    - Values that research, standards, or other sources suggest for the metric, e.g. as a desired value or a limit, for a given application and subject type.
  * - Subject type
    - The type of entity that the metric is computed for, mainly distinguishing between humans and automation.
  * - Scenario type
    - The types of scenarios that the metric is suitable for.
  * - Inputs
    - The traffic entities and their properties that are needed to compute the metric.
  * - Output scale
    - The scale of the result (nominal, ordinal, interval, or ratio) along with its range and physical quantity.
  * - Reliability
    - How little the measurement deviates if a scene changes only slightly in its criticality.
  * - Validity
    - How closely the measurement reflects the actual probability and severity of an accident, with respect to the scenario type of the metric.
  * - Sensitivity
    - The share of actually critical situations that the metric, using its target values, identifies as critical (true positive rate).
  * - Specificity
    - The share of actually uncritical situations that the metric, using its target values, identifies as uncritical (true negative rate).
  * - Prediction model
    - The time window for which the predictions are useful, and the time mode: linear time considers a single future evolution of the scene, branching time considers multiple.

Metrics
~~~~~~~

Each criticality metric is described textually, accompanied by a formula.
Furthermore, its properties are described concisely.
The :doc:`property table </property-table>` compares the properties of all metrics at a glance.

.. toctree::
  :hidden:
  :caption: Overview

  /property-table

.. toctree::
  :hidden:
  :glob:
  :caption: Time-Scale Criticality Metrics

  /time-scale/*

.. toctree::
  :hidden:
  :glob:
  :caption: Distance-Scale Criticality Metrics

  /distance-scale/*

.. toctree::
  :hidden:
  :glob:
  :caption: Velocity-Scale Criticality Metrics

  /velocity-scale/*

.. toctree::
  :hidden:
  :glob:
  :caption: Acceleration-Scale Criticality Metrics

  /acceleration-scale/*

.. toctree::
  :hidden:
  :glob:
  :caption: Jerk-Scale Criticality Metrics

  /jerk-scale/*

.. toctree::
  :hidden:
  :glob:
  :caption: Index-Scale Criticality Metrics

  /index-scale/*

.. toctree::
  :hidden:
  :glob:
  :caption: Probability-Scale Criticality Metrics

  /probability-scale/*

.. toctree::
  :hidden:
  :glob:
  :caption: Potential-Scale Criticality Metrics

  /potential-scale/*

.. toctree::
  :hidden:
  :caption: References

  /references.rst
