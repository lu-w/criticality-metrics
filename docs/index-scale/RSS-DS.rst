Responsibility Sensitive Safety Dangerous Situation (RSS-DS)
============================================================

Description
-----------

The Responsibility Sensitive Safety (RSS) framework is designed to formally guarantee safety during an automated vehicle's drive.
It was developed to reflect a sound interpretation of law that leads to a efficient and verifiable AV behavior [Shalev-Shwartz2017]_.
To approach this goal, RSS states a set of mathematical rules.

For this, the safe lateral and longitudinal distances :math:`d_\mathit{min}^\mathit{lat}` and :math:`d_\mathit{min}^\mathit{long}` are formalized, depending on the current road geometry. 
The metric RSS-DS for the identification of a dangerous situation :math:`S` with a set of actors :math:`\mathcal{A}` is defined as

.. math::
	\mathit{RSS}\text{-}\mathit{DS}(A_1, \mathcal{A}) =
	\begin{cases}
		1, \exists A_i \in \mathcal{A}\setminus\{A_1\}. d^\mathit{lat}(A_1, A_i) < d_\mathit{min}^\mathit{lat} \wedge d^\mathit{long}(A_1, A_i) < d_\mathit{min}^\mathit{long}, \\
		0, \text{otherwise.}
	\end{cases}

Note that to determine :math:`d_\mathit{min}^\mathit{lat}` and :math:`d_\mathit{min}^\mathit{long}`, different prediction models are utilized to estimate which distances are classified as safe, e.g. for intersections, highways, and unstructured roads.

Note that RSS has been shown to not consider certain edge cases, e.g. during braking maneuvers and on varying road surfaces and slopes, as well as the issue of perception uncertainty [Koopman2019]_.

Intel published an open-source C++ reference implementation of RSS, `ad-rss-lib <https://github.com/intel/ad-rss-lib>`_, which is now abandoned: it was archived in August 2025 and is no longer maintained.

An extension of RSS-DS measures the temporal extent to which the ego was not able to mitigate the dangerous situation [Jesenski2020]_.
In accident research, a similar concept of classifying situations as safe and unsafe depending on longitudinal stopping distances was introduced as the Stopping Distance Index (SDI) [Oh2006]_.
In turn, the SDI is partially based on the idea of the Potential Index for Collision with Urgent Deceleration (PICUD) [Uno2002]_, both comparing the stopping distances of the lead and following vehicle under emergency braking.

Properties
----------

Run-time capability
~~~~~~~~~~~~~~~~~~~

Yes

Target values
~~~~~~~~~~~~~

Not necessary

Subject type
~~~~~~~~~~~~

Road vehicles (esp. suitable for automated vehicles, but also possible to evaluate human drivers)

Scenario type
~~~~~~~~~~~~~

RSS ODD (also suited for urban, unstructured scenarios)

Inputs
~~~~~~

:math:`d^\mathit{lat}(A_1, A_i)` and :math:`d^\mathit{long}(A_1, A_i)` for all :math:`A_1 \neq A_i`, response time :math:`\rho` and other inputs required to predict :math:`d^\mathit{lat}_\mathit{min}` and :math:`d^\mathit{long}_\mathit{min}`

Output scale
~~~~~~~~~~~~

:math:`\{0,1\}`, number, nominal scale

Reliability
~~~~~~~~~~~

Medium, the nominal nature of the metric's scale can lead to fluctuations if vehicles exist close the boundaries of the safe distances

Validity
~~~~~~~~

High, depending mainly on the validity of the safe distance definition of the scenario (e.g. highways or unstructured roads) [Chai2019]_ and on suitable parameter values, while varying road surfaces and slopes are not considered [Koopman2019]_. For car-following [Xu2021]_ and cut-in scenarios [Liu2021]_, RSS with calibrated parameters increased the safety performance of a simulated ACC on critical events, which were identified by other metrics and human annotation. This gives some evidence of validity relative to the employed measurements [Westhofen2026]_

Sensitivity
~~~~~~~~~~~

High, due to over-approximation of safe space [Chai2019]_, although reduced for edge cases [Koopman2019]_; formal safety proofs exist for the longitudinal direction [Strauss2023]_

Specificity
~~~~~~~~~~~

Medium, as not every violation of a safe space directly implies high criticality [Chai2019]_, but depends on the definition of the safe distances

Prediction model
~~~~~~~~~~~~~~~~

Time window
^^^^^^^^^^^
Depends on model for :math:`d_\mathit{min}` prediction, for single lane roads :math:`\rho + \mathit{TTB}`

Time mode
^^^^^^^^^
Linear time
