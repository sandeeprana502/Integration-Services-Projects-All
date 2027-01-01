**International Journal of Computers and Applications** 



**[ISSN: (Print) (Online) Journal homepage: www.tandfonline.com/journals/tjca20](https://www.tandfonline.com/journals/tjca20?src=pdf)** 



# **Energy-efficient resource allocation for NOMAMEC system under imperfect successive interference cancellation** 

### **Sandeep Singh Rana, Gaurav Verma & O. P. Sahu** 

**To cite this article:** Sandeep Singh Rana, Gaurav Verma & O. P. Sahu (2024) Energy-efficient resource allocation for NOMA-MEC system under imperfect successive interference cancellation, International Journal of Computers and Applications, 46:10, 911-920, DOI: <u>[10.1080/1206212X.2024.2397014](https://www.tandfonline.com/action/showCitFormats?doi=10.1080/1206212X.2024.2397014)</u> 

**To link to this article:** <u>https://doi.org/10.1080/1206212X.2024.2397014</u> 











Published online: 05 Sep 2024. [Submit your article to this journal](https://www.tandfonline.com/action/authorSubmission?journalCode=tjca20&show=instructions&src=pdf) Article views: 27 [View related articles](https://www.tandfonline.com/doi/mlt/10.1080/1206212X.2024.2397014?src=pdf) [View Crossmark data](http://crossmark.crossref.org/dialog/?doi=10.1080/1206212X.2024.2397014&domain=pdf&date_stamp=05%20Sep%202024) 



Full Terms & Conditions of access and use can be found at https://www.tandfonline.com/action/journalInformation?journalCode=tjca20 

INTERNATIONAL JOURNAL OF COMPUTERS AND APPLICATIONS 2024, VOL. 46, NO. 10, 911–920 https://doi.org/10.1080/1206212X.2024.2397014 



## **Energy-efficient resource allocation for NOMA-MEC system under imperfect successive interference cancellation** 

Sandeep Singh Rana , Gaurav Verma and O. P. Sahu 

Department of Electronics and Communication Engineering, National Institute of Technology Kurukshetra, Kurukshetra, India 

**ABSTRACT ARTICLE HISTORY** Non-Orthogonal Multiple Access-Mobile Edge Computing (NOMA-MEC) is a promising technique in meeting Received 5 January 2024 the demand of high spectral efficiency and enhancing computational capability for the connected devices. Accepted 21 August 2024 However, minimizing the total energy consumption in an NOMA-MEC system is still a challenging task, and **KEYWORDS** under the condition of imperfect successive interference cancellation (Im-SIC), this challenge becomes even Im-SIC; NOMA-MEC; power bigger. This paper proposes a joint optimization problem which can be further classified into three subproballocation; task offloading lems: subchannel assignment, dynamic power allocation, and task offloading factor. Under Im-SIC condition, factor; user pairing the mathematical relation between the three sub problems is also formulated to facilitate the joint optimization towards minimizing the total energy consumption, while maintaining the minimum sum-rate capacity for all the individual paired users. Simulation results validate the proposed analysis and it is concluded that task offloading factor and error propagation are inversely proportional to each other. For a given task offloading factor of _β_ = 0.5, in comparison to random allocation schemes, the total energy consumption in the proposed scheme reduces by 0.41% at 0 dBm and 15.82% at 20 dBm. 

#### **1. Introduction** 

NOMA is an advanced technique designed to boost wireless communication efficiency by allowing multiple users to simultaneously share the same time-frequency resources [1,2]. Unlike traditional orthogonal multiple access (OMA) schemes which allocate separate time or frequency resources to each user, NOMA enables several users to use the same time-frequency resources concurrently. It achieves this by differentiating users through varying power levels or other multiplexing methods [3–5]. NOMA can minimize latency by enabling simultaneous data transmission from multiple devices. This capability is vital for real-time IoT applications, such as remote control, mobile automation, autonomous vehicles, and augmented reality, where prompt communication is critical [6–8]. Low latency and high-throughput requirements limit the computational capacity as well as usability of the IoT devices. Since IoT devices are both battery powered and energy limited, mobile edge computing helps by placing computational resources nearer to these devices through servers positioned at the network edge [9]. This proximity reduces the distance that data must travel to and from central cloud servers, thereby significantly lowering latency [10,11]. While IoT provides the foundational network of connected devices, MEC augments this by enabling faster data processing, improved security, and more efficient use of network resources [12]. Integrating MEC and NOMA technologies significantly advances modern wireless networks by leveraging their respective strengths [13]. MEC’s ability to process complex computations and manage large data volumes works seamlessly with NOMA’s efficient use of bandwidth. This combination enhances the network’s capacity to support more users and boost performance for real-time applications, such as augmented reality and autonomous driving, ensuring both high capacity and low latency [14]. Ultimately, 

the integration of MEC and NOMA results in a more robust, scalable, and high-performance network environment [15]. 

#### **_1.1. Related work_** 

Various researchers provide a comprehensive overview of hybrid NOMA-MEC system, detailing its potential use cases and applications in 5G and beyond [16–20]. They also summarize insights from testbeds and experimental evaluations, addressing challenges and suggesting potential future directions based on cutting-edge research. Reducing the weighted sum of energy consumption and delay (WSED) in a hybrid NOMA-MEC system involves the joint optimization of power, time, and user grouping, as detailed in [21]. In the paper [22], the authors examined how to optimize transmit beamforming, power, and time allocations to satisfy the computation needs of both strong and weak users, thereby improving overall system performance. Simulated Annealing (SA) technique helps allocate users to channels, distribute power across each channel, and determine the power ratio among users [23]. SA outperforms the existing numerical methods by almost 22% less computational time along with achieving sufficient reliability. 

In [24], the authors examined how to optimize both communication and computation resource allocation in a multi-user, multi-server system to maximize the number of users served while minimizing total energy consumption. Further addressing the energy consumption issue, [25] focuses on optimizing power allocation, transmission time, and task offloading partitions using a successive convex approximation algorithm. A low-complexity online task offloading algorithm using Lyapunov optimization is proposed to maximize the throughput and fairness of the NOMA-MEC network 

Department of Electronics and Communication Engineering, 

**CONTACT** Sandeep Singh Rana [sandeeprana502@gmail.com, sandeep_61900114@nitkkr.ac.in](mailto:sandeeprana502@gmail.com) National Institute of Technology Kurukshetra, Kurukshetra 136 119, India 

© 2024 Informa UK Limited, trading as Taylor & Francis Group 

912 S. S. RANA ET AL. 

by simultaneously optimizing the offloading decisions and resource allocation problem using partial device knowledge [26]. 

An optimal task offloading and resource allocation algorithm for both single-user (OTORA-SU) and multi-user (OTORA-MU) scenarios is proposed [27]. This algorithm speeds up convergence, achieves near-optimal performance, and minimizes user energy consumption in an NOMA-enabled multi-access MEC system. In [28], the authors present a stochastic optimization problem aimed at energy-efficient task offloading (EETO) to enhance task scheduling and computing resource allocation in NOMA-assisted dynamic task offloading for IoT devices. Joint optimization of offloading decisionmaking, vehicular user equipment’s (VUE) clustering, subchannel and computation resource allocation and transmission power control is achieved to minimize the total system cost in NOMA-MEC system [29]. In [30], the total energy consumption of all users is minimized by optimizing the transmission power, offloading data and time allocation in a uplink NOMA-based MEC network. The benefits of integrating NOMA with MEC are also useful in delay or latency critical applications [31]. For hybrid NOMA-OMA, i.e. hybrid NOMA, pure NOMA, and pure OMA offloading methods, power allocation between two energy constraint IoT users is optimized through a latency minimization problem [32,33]. In the vehicular network [34], the average task completion latency minimization problem for vehicle terminal (VT) is addressed by applying sojourn time constraint to computation offloading and resource allocation problem. It improves the latency performance for an average task completion latency minimization problem. The authors propose two iterative algorithms, based on the Dinkelbach method and Newton’s method, to reformulate the delay minimization problem in non-orthogonal multiple access (NOMA)-assisted mobile edge computing (MEC) [35]. To maximize the throughput in a multiuser MEC system, authors have jointly optimized the offloading sequence, length of sensing–offloading–computing time and computation resource allocation based on time division multiple access (TDMA) and NOMA for multi-use offloading throughput maximization [36]. A user cluster matching algorithm (UCMA) and mean field-deep deterministic policy gradient (MF-DDPG) algorithm are proposed to minimize the energy consumption and task delay [37]. For NOMA-MEC network [38], authors have addressed the resource allocation problem for multi-user, multi-base station where users can offload their task to multi-base station. A closed-form expression including task assignment and power allocation for one user two base station case via bi-level programming method is also derived. In multi-user multi-BS scenario, task assignment, power allocation, and user association problem are also addressed to minimize the energy consumption. 

In [39], a cooperative multi-agent deep reinforcement learning (CMADRL)-based framework is proposed to exploit the decentralized offloading policies for allocating task offloading and local execution power at each user. Using reinforcement learning (RL) deep Q-Learning algorithm (DQN) [40], the optimal user combination state is obtained to minimize the system offloading latency. A deep reinforcement learning (DRL) algorithm with soft actorcritic (SAC) is proposed to determine the near-optimal offloading ratio and transmission time [41]. Dynamic voltage frequency scaling (DVFS) and Im-SIC decoding impact are also considered while analyzing the energy minimization for NOMA-MEC system. To facilitate partial computation offloading and channel resource allocation in dynamic networks, the authors have employed a deep reinforcement learning (DRL) algorithm that leverages the benefits of both actor-critic and deep Q-network methods [42]. In [43], the authors present a joint optimization strategy for task offloading and resource allocation, modeled as a Markov decision process (MDP). They enhance this framework by proposing 

a deep reinforcement learning (DRL) approach that utilizes multiple deep neural networks (DNNs) to approximate various statistical models for both continuous and discrete control. A deep-RL for online computation offloading (DRLOCO-MNM) algorithm is proposed to tackles the challenges of computation offloading and subcarrier allocation problem for multi-carrier NOMA-MEC system in [44,45]. 

#### **_1.2. Motivation and contribution_** 

As explained in related work, various studies have been performed to explore the channel resource allocation in NOMA-MEC system. However, energy minimization is still a challenging task [15,46–50]. This paper proposes an exhaustive search (ES) technique for jointly optimizing the subchannel assignment, dynamic power allocation, and task offloading factor to minimize the energy consumption in NOMA-MEC system under Im-SIC constraints. 

Under the proposed approach, we achieve significant improvement in energy and system efficiency for NOMA-MEC system. Below are the key contributions of the paper: 

- A joint optimization problem is formulated to minimize the energy consumption required in uplink NOMA-MEC system. A closed-form equation is derived to determine the relation between error propagation, task offloading factor and maximum transmission time. 

- The non-convex optimization problem is divided into three subproblems, i.e. user subchannel assignment, dynamic power allocation, and task offloading factor, all aimed at minimizing energy consumption. Additionally, to enhance system efficiency, it is essential to ensure that the minimum sum-rate capacity of individual paired user is not compromised. 

The subsequent sections of this paper are structured as follows. Section 2 presents the system model and problem formulation. Section 3 details the proposed joint optimization problem for the NOMA-MEC system. Section 4 discusses the simulation results, while Section 5 offers conclusion and future research directions. This paper concludes with statements on competing interests and funding, as well as data availability. 

#### **2. System model and problem formulation** 

Consider an uplink NOMA transmission system comprises of the base station (BS) and a total number of _n_ users denoted by set _N_ = {1, 2, _. . ._ , _n_ }. Due to limited computation capacity of users, they offload their task to the near-by connected BS. We have equipped BS with MEC server which can perform very large computations in fraction of milliseconds. It is assumed that time taken in processing and result downloading is negligible compared to uplink time as shown in Figure 1. 

Let us assume _Tk_ , _n_ is the time taken by n _th_ users in _kth_ subchannel and _T_ max maximum time taken for task uploading. _Ck_<sup>_loc_</sup> , _n_<sup>represents</sup> the computation capacity of users in cycle per second. The number of CPU cycle per bits and power consumed per cycle is denoted by _μ_ and _α_ respectively. 

Let _Uk_ , _n_ denotes the total number of bits to be processed for the _nth_ users in _kth_ subchannel. This total comprising _βk_ , _n_ ∗ _Uk_ , _n_ task offloading bit and _(_ 1 − _βk_ , _n)_ ∗ _Uk_ , _n_ locally computed bits. Here, _βk_ , _n_ ∈ [0, 1] represents the task offloading bits factor, and _Rk_ , _n_ is the transmit data rate for _nth_ user in _kth_ subchannel. Then the total time consumption in both task offloading, _Tk_<sup>_off_</sup> , _n_<sup>, and local execution,</sup><sup>_T_</sup> _k_<sup>_loc_</sup> , _n_<sup>,</sup> 

INTERNATIONAL JOURNAL OF COMPUTERS AND APPLICATIONS 913 

is given by Pan et al. [25] and Wang et al. [15], 



<!-- Start of picture text -->
Tk off , n = βk , n  ∗ Uk , n (1)<br>Rk , n<br>Tk loc , n = ( 1 − βk , n)  ∗ μ  ∗ Uk , n . (2)<br>C loc<br>k , n<br><!-- End of picture text -->

We have considered that each user has different task offloading bits requirement. Considering the transmitted power _Pk_ , _n_ at _nth_ user in _kth_ subchannel, we can determine the total energy consumption for task offloading and local execution respectively using the following equation: 



<!-- Start of picture text -->
Ek off , n =  Pk , n  ∗ T k off , n (3)<br><!-- End of picture text -->



<!-- Start of picture text -->
Ek loc , n =  α  ∗ μ  ∗ ( 1 − βk , n)  ∗ Uk , n  ∗ (C k loc , n ) 2. (4)<br><!-- End of picture text -->

During task offloading, each users have different channel condition and transmitted power according to the location and interference observed. At BS, the received signal can be expressed as 



<!-- Start of picture text -->
k n<br>r = � � hi , j  ∗ � Pi , j  ∗ xi , j  +  νi , j , (5)<br>i =1 j =1<br><!-- End of picture text -->

where _νi_ , _j_ represents the additive white Gaussian noise (AWGN) present in each subchannel and _xi_ , _j_ = _βi_ , _j_ ∗ _Ui_ , _j_ represents the total task offloading bits to be processed by MEC server. _hi_ , _j_ =<sup>~~�~~</sup> _λi_ , _jgi_ , _j_ is the channel gain coefficient of _jth_ user in _ith_ subchannel, _gi_ , _j_ and _λi_ , _j_ are the small- and large-scale fading coefficients for a Rayleigh fading channel respectively described in Equation (6): 



<!-- Start of picture text -->
λo<br>λi , j = (6)<br>� (xBS  − xn) 2 +  (yBS  − yn) 2 +  H 2 ( 1 χ) ,<br><!-- End of picture text -->

where _λo_ is the channel power gain at 1m, _H_ is the altitude of base station and _χ_ is the path loss exponent. In an Im-SIC, base station is not able to decode users properly and there is an error propagation due to Im-SIC constraint denoted by _ϵ_ ∈ [0, 1]. Here, 0 means perfect-SIC and 1 means Im-SIC. At _kth_ subchannel, the transmission rate for each first user and second user can be calculated using the following equations [51]: 



<!-- Start of picture text -->
Pk ,1 ∗| hk ,1| 2<br>Rk ,1 =  B  log2 1 + (7)<br>� ϵ  ∗ Pk ,2 ∗| hk ,2| 2 +  σ 2 �<br>Pk ,2 ∗| hk ,2| 2<br>Rk ,2 =  B  log2 1 + (8)<br>� Pk ,1 ∗| hk ,1| 2 +  σ 2 �<br><!-- End of picture text -->

Users are decoded based on their channel coefficient in decreasing order such that, i.e. | _hk_ ,1|<sup>2</sup> _>_ | _hk_ ,2|<sup>2</sup> . We have assigned only two users to each subchannel. Also, within each subchannel, more power is allocated to the users with a lower channel gain coefficient to maintain the minimum transmission rate constraints [52]. In case of OMA signal transmission, the maximum achievable data rate for second and first users in _kth_ subchannel is calculated as follows: 



<!-- Start of picture text -->
R OMA k ,2 = 1 2 ∗ B  ∗ log2 �1 + Pk ,2 σ | h 2 k ,2|2 � (9)<br>R OMA k ,1 = 1 2 ∗ B  ∗ log2 �1 + Pk ,1 σ | h 2 k ,1|2 � (10)<br><!-- End of picture text -->

#### **3. Optimization problem** 

The goal of this optimization problem is to reduce the total energy consumption for all users. Mathematically, it can be expressed as 



<!-- Start of picture text -->
k n<br>min (E)  = � � bi , j [ Ei off , j +  E i loc , j ], (11)<br>β , P<br>i =1 j =1<br><!-- End of picture text -->

subject to 



<!-- Start of picture text -->
k<br>� bi , j = 1 & bi , j ∈{0, 1} (11a)<br>i =1<br>n<br>� bi , j = 2, ∀ i  ∈ k (11b)<br>j =1<br><!-- End of picture text -->



<!-- Start of picture text -->
0 ≤ βi ≤ 1 (11c)<br><!-- End of picture text -->



<!-- Start of picture text -->
βi , jUi , j ≤ Ri , jTi off , j (11d)<br><!-- End of picture text -->



<!-- Start of picture text -->
μ( 1 − βi , j)Ui , j ≤ Ti loc , j C i loc , j , (11e)<br><!-- End of picture text -->

where _bi_ , _j_ is the binary variable for subchannel allocation. Equations (11a) and (11b) ensure that maximum 2 users are allocated per subchannel and all users are paired uniquely within the total number of allocated subchannels. Equation (11c) defines the range of task offloading factor. Equations (11d) and (11e) define the maximum time constraints for task offloading & local execution time respectively. The objective function can be further simplified by substituting Equations (3) and (4) in Equation (11a). 



<!-- Start of picture text -->
k n<br>min (E)  = � � bi , j [ Pi , j  ∗ Ti off , j<br>β , P<br>i =1 j =1<br>+  α  ∗ μ  ∗ ( 1 − βi , j)  ∗ Ui , j  ∗ (Ci loc , j ) 2] (12)<br><!-- End of picture text -->

subject to the constraints in 



<!-- Start of picture text -->
( 11a ) , ( 11b ) , ( 11c ) , ( 11d ) , and  ( 11e ) (12a)<br><!-- End of picture text -->

where _(Ci_<sup>_loc_</sup> , _j_<sup>_)_2ensurestheindividualcapacityofpaired</sup><sup>_nth_user</sup> within the _kth_ subchannel at local device end. 

The amount of time taken by objective function to calculate the minimum total energy consumed can be determined in terms of time complexity as _O(βPkn)_ . Here, _β_ represents the task offloading factor, which influences the total energy computation for processing at local end. The parameter _P_ indicates the fraction of power allocated to each user within the subchannel. The terms _k_ and _n_ refer to the number of subchannels and total number of users respectively. Together, these parameters determine the overall computational effort and time complexity for our NOMA-MEC system. 

#### **_3.1. Subchannel assignment_** 

To address the subchannel assignment problem, the binary variable _bi_ , _j_ needs to be properly defined in the following constraints (11a), (11b) and (11c). 

For subchannel assignment, we have considered the two techniques: random channel assignment (RA) and exhaustive search (ES) technique. In RA technique, any two users are paired randomly within the subchannel. In ES technique, iterations are performed to 

914 S. S. RANA ET AL. 



<!-- Start of picture text -->
Total Time Duration (T)<br>Task Oflloading Time Local Computation<br>Time<br>X<br>Tk, nloc<br>MEC Server<br>Local Computing Server<br>Device<br>A<br>NOMA Transmission link<br>NOMA Device Pairing<br>Base<br>Station<br>↔<br><!-- End of picture text -->

**Figure 1.** System Model. 

determine the optimized paired users within the subchannel. For the given task offloading factor, the minimum energy consumption is also taken into consideration while determining the optimized paired users as described in below Algorithm 1. 

#### **_3.2. Task offloading and power allocation coefficients_** 

Power allocation coefficients for first and second users in _kth_ subchannel can be determined using Equations (7) and (8) with given _T_<sup>_off_</sup> as follows: _k_ , _n_<sup>=</sup><sup>_<u>βk</u>_</sup><sup><u>,</u></sup> _R_<sup>_<u>n⋆</u>_</sup> _k_ ,<sup>_U_</sup> _n_<sup>_<u>k</u>_</sup><sup><u>,</u></sup><sup>_<u>n</u>_</sup> 

**Algorithm 1** Subchannel Assignment 

Let us consider the initial number of users and subchannel are _n_ and _k_ = _n/_ 2. Default values of _n_ and _k_ are 10 and 5 respectively. Number of iteration, iter **For** _iter_ ∈ [0, 2, _. . ._ 999] Random Channel Assignment - 2 user paired system: ( _U_ 1,1<sup>_iter_,</sup><sup>_U_</sup> 1,2<sup>_iter)_,</sup><sup>_. . . (U_</sup> _k_<sup>_iter_</sup> , _n_ −1<sup>,</sup><sup>_U_</sup> _k_<sup>_iter_</sup> , _n_<sup>_)_</sup> Power allocation at _kth_ subchannel in _iterth_ iteration between _(n_ − 1 _)th_ and _nth_ users respectively: ( _Pk_<sup>_iter_</sup> , _n_ −1<sup>,</sup><sup>_P_</sup> _k_<sup>_iter_</sup> , _n_<sup>)</sup> Calculate the total energy consumption at _iterth_ iteration: _Etot_<sup>_iter_=</sup><sup>_E_</sup> 1,1<sup>_iter_+</sup><sup>_E_</sup> 1,2<sup>_iter_+ · · · +</sup><sup>_E_</sup> _k_<sup>_iter_</sup> , _n_ −1<sup>+</sup><sup>_E_</sup> _k_<sup>_iter_</sup> , _n_ **Output:** 

Find the _mth_ index which consumes the minimum energy consumption among the _iterth_ iteration, the total energy consumption is calculated as 



<!-- Start of picture text -->
E min = min (Etot 0 ,  E tot 1 ,  E tot 2 ,  . . .  ,  E tot iter)<br>Exhaustive Search Channel Assignment Pairs:<br>(Uk m ,1 ,  U k m ,2 ) ,  . . . (U k m , n −1 ,  U k m , n )<br>End For<br><!-- End of picture text -->

Constraint in Equation (11b) is used to restrict the number of allocated users within the subchannel for both RA and ES techniques. The ES technique enables efficient pairing of users to minimize energy consumption for any given task offloading factor. 



<!-- Start of picture text -->
Pk ,2| hk ,2| 2 βk ,2 Uk ,2<br>B ∗ T max − 1 )  ≃ Θ k ,1 (13)<br>Pk ,1| hk ,1| 2 +  σ 2 ≥ ( 2<br>Pk ,1| hk ,1| 2 βk ,1 Uk ,1<br>B ∗ T max − 1 )  ≃ Θ k ,2 , (14)<br>ϵ  ∗ Pk ,2| hk ,2| 2 +  σ 2 ≥ ( 2<br><!-- End of picture text -->

where Θ _k_ ,1<sup>and</sup> Θ _k_ ,2<sup>are the exact values for the given task offload-</sup> ing factor. Substituting _Pk_ ,1| _hk_ ,1|<sup>2</sup> from Equation (14) to (13), we can determine the _Pk_ ,2| _hk_ ,2|<sup>2</sup> coefficient in terms of Θ _k_ ,1<sup>and</sup> Θ _k_ ,2<sup>. After</sup> rearranging the terms, the equations reduced to the lower bound condition as follows: 



<!-- Start of picture text -->
Θ k ,1 Θ k ,2 σ  2 + Θ k ,2 σ  2<br>Pk ,2 ≥ (15)<br>( 1 − Θ3 k ,1 Θ k ,2 ) | h k ,2 |2<br>Θ3 k ,1 Θ k ,2 σ  2 + Θ k ,1 σ  2<br>Pk ,1 ≥ (16)<br>( 1 − Θ∂ k ,1 Θ k ,2 ) | h k ,1 |2<br>( −2 ϵ 2 Θ 2 k ,1 σ  2 − 2 Θ3 k ,2 σ  2 )( 1 − Θ3 k ,1 Θ k ,2 ) 2<br>+2 ( 1 − Θ3 k ,1 Θ k ,2 )( − Θ3 k ,2 )(€Θ k ,2 σ  2 +  σ  2<br>dd Θ 2 P 2 kk ,1,1 = −2 ϵ 2 Θ k ,1 ( Θ 1 −2 k ,2 Θ3 σ  2 − k ,1 Θ 2 Θ3 k ,2 ) k 4 ,1 | Θ h kk ,1,2 | σ 2  2 ) (17)<br>( − Θ3 2 k ,1 σ  2 − Θ3 k ,1 σ  2 )( 1 − Θ3 k ,1 k ,2 ) 2<br>+2 ( 1 − Θ3 k ,1 Θ k ,2 )( − Θ3 k ,1 )(Θ k ,1 σ  2 +  σ  2<br>dd 2 Θ P 2 kk ,2,2 = −2 Θ3 2 k ,1 ( Θ 1 − k ,2 Θ3 σ  2 − k ,1 2 Θ3 k ,2 k ) ,1 4| h kk ,1,2 | σ 2 2 ) (18)<br><!-- End of picture text -->

INTERNATIONAL JOURNAL OF COMPUTERS AND APPLICATIONS 915 

By comparing the first derivatives of _Pk_ ,1 and _Pk_ ,2 w.r.t. Θ _k_ ,1<sup>and</sup> Θ _k_ ,2 to zero respectively, we can determine the optimum power allocation coefficient as follows: 



<!-- Start of picture text -->
d Pk ,1 = Θ3 k ,2 σ  2 +  σ  2 − 2 ϵ 2 Θ k ,1 Θ 2 k ,2 σ  2 − 2 Θ3 k ,1 Θ k ,2 σ  2 (19)<br>d Θ k ,1 ( 1 − Θ3 k ,1 Θ k ,2 ) 2| h k ,1 |2<br>d Pk ,2 = Θ k ,1 σ  2 +  σ  2 − 2 Θ3 2 k ,1 Θ k ,2 σ  2 − 2 Θ3 k ,1 Θ k ,2 σ  2 . (20)<br>d Θ k ,2 ( 1 − Θ3 k ,1 Θ k ,2 ) 2| h k ,2 |2<br><!-- End of picture text -->

In Equations (17) and (18), we have determined the second derivative of Equations (19) and (20) to determine whether the points give maximum or minimum value. As the second-order derivative terms are negative, we can obtain optimum power allocationcoefficients fromEquations (19) and (20)as follows: 



<!-- Start of picture text -->
1<br>ϵ = . (21)<br>2 Θ k ,1 Θ k ,2<br><!-- End of picture text -->

From Equations (15) and (16), first power allocation coefficients _Pk_ ,1 and _Pk_ ,2 are influenced by error propagation factor _ϵ_ as well as on task offloading factors of both users _βk_ ,1 and _βk_ ,2 present within the subchannel. Second, within a given subchannel, error propagation is inversely proportional to the multiplication of task offloading factors of both users. Third, the task offloading factor of first user is inversely proportional to the task offloading factor of second user. Task offloading factor is also proportional to the maximum transmission time 2<sup>1</sup><sup>_/(time)_</sup> . As the maximum transmission time increases, the task offloading factor approaches to 1, resulting in 0 local computation at the device end. This deviates from our approach of partial offloading and significant increase in uploading as well as in result downloading time. 

#### **4. Simulation results** 

This section shows the simulation results to confirm how well the proposed NOMA-MEC system works under Im-SIC conditions. 

**Table 1.** Simulation Parameters. 

|Parameter|Value|
|---|---|
|Carrier Frequency,_f_|1 GHz|
|AWGN Spectral Density,_No_|−174 dBm/Hz|
|Path loss exponent,_χ_|3.76|
|Altitude,_H_|500 m|
|Bandwidth, BW|1 MHz|
|Transmit Power,_Ptot_|46 dBm<br>|
|Power Consumption Coefficient,_α_|2×10<sup>−28</sup><br>|
|Maximum Task Offloading Bits,_Uk_,_n_|2×10<sup>5 </sup>bits<br>|
|Error Propagation Coefficient,_ϵ_<br>|1×10<sup>−6</sup>|
|Number of Users, N<br>|10|
|Local Computation Capacity in (cycle per second),_C_<sup>_loc_</sup><br>_k_,_n_|1.5 GHz<br>|
|Number of CPU cycle per bits,_μ_|10<sup>3</sup>|
|Maximum Execution Time,_T_max|0.01 s|
|Iteration, iter|1e3|



Unless stated otherwise [15], it is supposed to use the carrier frequency in frequency range 1 (FR1) with the default parameters specified in Table 1. For low-latency applications, FR1 (450 MHz to 6 GHz) is effective as it offers sufficient bandwidth and relatively low propagation delay. 

For low task offloading factor, increase in maximum transmission time adversely impacts on error propagation coefficient which is depicted through Equation (21) as well as in Figure 2. Conversely, for higher maximum transmission time, with increase in task offloading factor there is sharp decline in the error propagation coefficient. This is because, with increase in task offloading factor, base station is successfully able to decode the far users signal. As the task offloading factor (i.e. _β_ = 1) increases, the error propagation coefficient reduces to a significantly low value of 5.41 × 10<sup>−11</sup> . 

The difference in optimized power allocation coefficient between near and far user in same subchannels for _N_ = 10 users is illustrated in Figure 3. It maintains the property of keeping the total power allocated to both users within the subchannel consistent. Practically, for better quality of service among users within a subchannel, near user has smaller power coefficient and far user have larger power 



<!-- Start of picture text -->
5 N=10 users,Tmax = 0.01<br>3<br>N=20 users,Tmax = 0.01<br>N=40 users,Tmax = 0.01<br>4 N=10 users,Tmax = 0.0275<br>N=20 users,Tmax = 0.0275<br>N=40 users,Tmax = 0.0275<br>3<br>0.85<br>2 0.80<br>0.75<br>0.70<br>1<br>0<br>Overa l  E r o Prop a gtion Coe fi cent(Im-SIC),<br>0.2 0.4 0.6 0.8 1.0<br>Task Offloading Factor, β<br><!-- End of picture text -->

**Figure 2.** Task offloading factor versus overall error propagation coefficient _ϵ_ . 

916 S. S. RANA ET AL. 



<!-- Start of picture text -->
1.0 章<br>0.8<br>β=0.5,RA-NU<br>0.6 β=0.5,RA-FU<br>β=0.5, Proposed ES-NU<br>β=0.5, Proposed ES-FU<br>For Near and Far Users0.4 β=1, Proposed ES-NU<br>β=1,Proposed ES-FU<br>0.2<br>Opt i mzed Power A l ocation Coe fi cents<br>0.0 吉<br>1 2 3 4 5<br>At each Sub-Channel For N=10 users<br>Optimized power allocation coefficients among the individual sub channel for  N = 10 users.  ϵ = 10 10 −66 .<br>Local Computation ★<br>NOMA-RA<br>Proposed NOMA-ES<br>40 * OMA-RA<br>OMA-ES<br>30<br>20<br>10<br>Total Energy Consumption (in Joule)<br>0<br>0.2 0.4 0.6 0.8<br>Task Offloading Factor,β<br><!-- End of picture text -->

**Figure 3.** Optimized power allocation coefficients among the individual sub channel for _N_ = 10 users. _ϵ_ = 10 10<sup>−66</sup> . 

**Figure 4.** Total power consumption versus task offloading factor _β_ . 

coefficient factor. Variation in power allocation coefficient within the subchannel is to ensure minimum sum-rate capacity of the paired users as well as preserving the dynamic nature of power allocation. 

Using the sum of local energy consumption for all users as a benchmark, Figure 4 shows the variation in total energy consumption of NOMA users under RA and ES techniques, as the task offloading factor increases. With the increase in task offloading factor, there is significant increase in total energy consumption of the users. It is also observed that NOMA-RA consumes more energy and it is gradually increased with the task offloading factor. Our proposed 

NOMA-ES scheme consumes less energy as well as there is little increase in energy consumption with task offloading than the other traditional schemes. 

Impact of increase in total transmit power can be analyzed from Figure 5. As transmit power increases, there is a minimal rise in energy consumption initially. However, at higher levels of transmit power, the total energy consumption increases sharply. At high transmit power of _Pt_ = 46 dBm and task offloading factor _β_ = 1, our proposed NOMA-ES scheme consumes less energy than the other schemes. However, with task offloading factor _β_ = 1, there is 

INTERNATIONAL JOURNAL OF COMPUTERS AND APPLICATIONS 917 



<!-- Start of picture text -->
20.0 NOMA-RA,β� 0.5<br>Proposed NOMA-ES, β– 0.5<br>17.5 Proposed NOMA-ES, β - 1<br>OMA-RA,β� 0.5<br>15.0<br>OMA-ES, β� 0.5<br>12.5 OMA-ES,β�1<br>10.0<br>7.5<br>5.0<br>Total Energy Consumptio n  (iJoule) 2.5<br>0.0<br>0 10 20 30 40<br>Transmit Power (in dBm)<br><!-- End of picture text -->

**Figure 5.** Total power consumption versus transmit power. 



<!-- Start of picture text -->
NOMA-RA,β-0.5<br>25 Proposed NOMA-ES, β- 0.5<br>Proposed NOMA-ES, β - 1<br>OMA-RA,β� 0.5<br>20 OMA-ES,β- 0.5<br>OMA-ES,β�1<br>●<br>15<br>★<br>10<br>Total Energy Consumption (in Joule) 中 电 串<br>第 第<br>第卡<br>5<br>0.0075 0.0100 0.012 5  0.0150 0.0175 0.0200 0.0225 0.0250<br>Maximum Transmission Time (in Second)<br><!-- End of picture text -->

**Figure 6.** Maximum transmission time versus total power consumption. 

an increase in both uploading transmission time and result downloading time. This leads to the conclusion that adopting a partial offloading approach is preferable for optimizing energy consumption in low-latency application scenarios. 

In terms of maximum transmission time, the proposed NOMAES consumes less energy, however, with increase in maximum transmission time there is increase in total energy consumption. This is because, with an increase in maximum transmission time, there is a significant loss of energy due to the lower transmission data rate, which leads to a higher error propagation coefficient and more 

re-transmission cases. Figure 6 illustrates how the maximum transmission time affects the total energy consumption. 

The impact of user mobility on the total energy consumption of the users is illustrated in Figure 7. For our proposed NOMA-ES scheme _β_ = 0.5 or 1, the total energy consumption remains same with respect to user location around BS as perform better than the relatively OMA-RA and OMA-ES schemes. 

Our analysis shows that the task offloading factor and power allocation among users within a subchannel affect energy consumption. To ensure both users in the subchannel maintain a minimum 

918 S. S. RANA ET AL. 



<!-- Start of picture text -->
45<br>NOMA-RA, β � 0.5<br>40 Proposed NOMA-ES, β- 0.5<br>Proposed NOMA-ES, β- 1<br>35 OMA-RA,β-0.5<br>OMA-ES,β- 0.5<br>30<br>OMA-ES,β-1<br>25<br>20<br>15<br>Total Energy Consumption (in Joule)10<br>5<br>100 200 300 400 500<br>Variation in User location (in Meter)<br><!-- End of picture text -->

**Figure 7.** User location versus total energy consumption. 

transmission rate, it is important to keep the task offloading factor and maximum transmission time as low as possible. In this regards, our proposed NOMA-ES approach is an effective method for determining the optimal subchannel assignment. It then uses this result to calculate dynamic power allocation and task offloading factors in large-scale device networks. 

#### **5. Conclusion and future scope** 

This paper jointly optimizes subchannel assignment, dynamic power allocation, and task offloading factors for an NOMA-MEC system under Im-SIC conditions. The proposed scheme demonstrates lower energy consumption compared to existing schemes. Dynamic power allocation strategy helps us to fulfill the individual requirement of the users while maintaining the minimum sum-rate capacity for each paired user. With ES technique, optimized paired users are obtained which helps to improve the spectral utilization. The relationship between error propagation, task offloading factor and maximum transmission time is also derived. In future, we will extend our research work to parallel computation complexity at MEC server, result downloading and data security enhancement. 

are wireless communication, wireless sensor network, 5G and digital communication, etc. 

**_Gaurav Verma_** is working as an assistant professor in the Department of Electronics and Communication (ECE) Engineering, National Institute of Technology Kurukshetra, India. He received his MTech degree in communication systems from National Institute of Technology, Tiruchirappalli (NITT), in 2012, and BTech degree in ECE Engineering from National Institute of Technology Raipur (NITRR), in 2010. He has completed his PhD degree from National Institute of Technology Kurukshetra. He has more than 40 research papers in various reputed international/national journals. His research interests include cognitive radio, wireless networking, wireless communications and next generation of communication systems. 

**_O. P. Sahu_** is presently working as a professor in the Department of Electronics and Communication Engineering, National Institute of Technology Kurukshetra, India. He received his Bachelor of Engineering (BE) degree in 1989 from Government Engineering College (GEC) Jabalpur, and Master of Technology (MTech) and PhD degrees from Kurukshetra University Kurukshetra (KUK), in 1999 and 2005, respectively. He has published more than 65 research papers in the refereed journals and more than 30 articles in international/national conferences. His research interests include signals and systems, digital signal processing, cognitive radio and digital communications, etc. 

#### **Disclosure statement** 

No potential conflict of interest was reported by the author(s). 

#### **Notes on contributors** 

**_Sandeep Singh Rana_** is a PhD research scholar in Department of Electronics and Communication Engineering, National Institute of Technology Kurukshetra, India. He received his Bachelor of Technology (BTech) degree in 2013 from Vaish College of Engineering, Rohtak, and Master of Technology (MTech) degree in 2017 from Deen Bandhu Chhoturam University of Science and Technology, Murthal, Haryana. He has also worked as a junior research fellow in Indira Gandhi Center of Atomic Research, Kalpakkam, Tamil Nadu. His areas of interests 



#### **Data availability statement** 

The authors confirm that the data supporting the findings of this study are available within the article. 

#### **ORCID** 

D _Sandeep Singh Rana_ http://orcid.org/0000-0001-5033-2538 _Gaurav Verma_ D http://orcid.org/0000-0002-9044-8612 

#### **References** 

[1] Nooh H, Won S, NG SX, et al. Optimal user pairing strategy for minimum power utilization in downlink non-orthogonal multiple access systems. IEEE 

INTERNATIONAL JOURNAL OF COMPUTERS AND APPLICATIONS 919 

Open J Commun Soc. 2024;5(May):4125–4137. doi: 10.1109/OJCOMS. 2024.3421382 

- [2] Dai L, Wang B, Ding Z, et al. A survey of non-orthogonal multiple access for 5G. IEEE Commun Surv Tutor. 2018;20(3):2294–2323. doi: [10.1109/COMST.2018.2835558](https://doi.org/10.1109/COMST.2018.2835558) 

- [3] Kucur O, Karabulut Kurt G, Shakir MZ, et al. A tutorial on nonorthogonal multiple access for 5G and beyond. Wireless Communications and Mobile [Computing. 2018. doi: 10.1155/2018/9713450](https://doi.org/10.1155/2018/9713450) 

- [4] Tao Y, Liu L, Liu S, et al. A survey: several technologies of nonorthogonal transmission for 5G. China Commun. 2015;12(10):1–15. doi: [10.1109/CC.2015.7315054](https://doi.org/10.1109/CC.2015.7315054) 

- [5] Zhang Z, Sun H, Hu RQ. Downlink and uplink non-orthogonal multiple access in a dense wireless network. IEEE J Sel Areas Commun. [2017;35(12):2771–2784. doi: 10.1109/JSAC.2017.2724646](https://doi.org/10.1109/JSAC.2017.2724646) 

- [6] Balevi E, Gitlin RD. A random access scheme for large scale 5G/IoT applications. In: IEEE 5G World Forum, 5GWF 2018 – Conference Proceedings, Silicon Valley, CA, USA. IEEE; 2018. [p.](https://doi.org/10.1109/5GWF.2018.8517065) 452–456. doi: 10.1109/5GWF.2018. 8517065 

- [7] Ding J, Nemati M, Ranaweera C, et al. IoT connectivity technologies and applications: a survey. IEEE Access. 2020;8:67 646–67 673. doi: [10.1109/Access.6287639](https://doi.org/10.1109/Access.6287639) 

- [8] Wang L, Hu Z, Liu S, et al. Application of non-orthogonal multiple access for IoT in food traceability system. In: Proceedings of 2019 IEEE 4th Advanced Information Technology, Electronic and Automation Control Conference, IAEAC 2019, no. IAEAC, Chengdu, China. 2019. p. 104–109. [doi: 10.1109/IAEAC47372.2019.8997818](https://doi.org/10.1109/IAEAC47372.2019.8997818) 

- [9] Abozariba R, Naeem MK, Patwary M, et al. NOMA-based resource allocation and mobility enhancement framework for IoT in next generation cellular networks. IEEE Access. 2019;7:29 158–29 172. doi: 10.1109/ACCESS. 2019.2896008 

- [10] Shahab MB, Abbas R, Shirvanimoghaddam M, et al. Grant-free nonorthogonal multiple access for IoT: a survey. IEEE Commun Surv Tutor. [2020;22(3):1805–1838. doi: 10.1109/COMST.9739](https://doi.org/10.1109/COMST.9739) 

- [11] Yuan C, Ni W, Zhang K, et al. User pairing and power allocation in untrusted multiuser noma for internet of things. IEEE Internet Things J. [2023;10(15):13 155–13 167. doi: 10.1109/JIOT.2023.3262512](https://doi.org/10.1109/JIOT.2023.3262512) 

- [12] Ding Z, Xu D, Schober R, et al. Hybrid NOMA offloading in multi-user MEC networks. IEEE Trans Wire Commun. 2022;21(7):1–15. doi: 10.1109/TWC. 2021.3139932 

- [13] Zheng G, Xu C, Long H, et al. MEC in noma-hetnets: A joint task offloading and resource allocation approach. In: IEEE Wireless Communications and Networking Conference (WCNC), Nanjing, China. IEEE; 2021. p. 1–6. [doi: 10.1109/WCNC49053.2021.9417280](https://doi.org/10.1109/WCNC49053.2021.9417280) 

- [14] Xue J, An Y. Joint task offloading and resource allocation for multi-task multi-server NOMA-MEC networks. IEEE Access. 2021;9:16 152–16 163. [doi: 10.1109/Access.6287639](https://doi.org/10.1109/Access.6287639) 

- [15] Wang K, Fang F, Da Costa DB, et al. Sub-channel scheduling, task assignment, and power allocation for OMA-based and NOMA-based MEC systems. IEEE Trans Commun. 2021;69(4):2692–2708. doi: 10.1109/TCO MM.2020.3047440 

- [16] Dulout R, Mendiboure L, Pousset Y, et al. Non-orthogonal multiple access for offloading in multi-Access edge computing: a survey. IEEE Access. 2023;11(September):118 983–119 016. doi: 10.1109/ACCESS.2023.3326 

   - 846 

- [17] Du J, Liu W, Lu G, et al. When mobile-edge computing (MEC) meets nonorthogonal multiple access (NOMA) for the internet of things (IoT): system design and optimization. IEEE Internet Things J. 2021;8(10):7849–7862. [doi: 10.1109/JIOT.2020.3041598](https://doi.org/10.1109/JIOT.2020.3041598) 

- [18] Qin H, Du H, Wang H, et al. Multi-objective optimization for NOMA-based mobile edge computing offloading by maximizing system utility. China Commun. 2023;20(12):156–165. doi: 10.23919/JCC.ea.2021-0252.202 302 

- [19] Pham QV, Fang F, Ha VN, et al. A survey of multi-access edge computing in 5G and beyond: fundamentals, technology integration, and state-of-the-art. [IEEE Access. 2020;8:116 974–117 017. doi: 10.1109/Access.6287639](https://doi.org/10.1109/Access.6287639) 

- [20] Liu Y, Tan C, Wang K, et al. Hybrid task offloading and resource optimization in vehicular edge computing networks. IEEE Wirel Commun Lett. [2024;13(6):1715–1719. doi: 10.1109/LWC.2024.3387983](https://doi.org/10.1109/LWC.2024.3387983) 

- [21] Zhu J, Wang J, Huang Y, et al. Resource allocation for hybrid NOMA MEC offloading. IEEE Trans Wire Commun. 2020;19(7):4964–4977. doi: [10.1109/TWC.7693](https://doi.org/10.1109/TWC.7693) 

- [22] Su B, Liu H, Meng J. Joint time and power allocation for wireless powered NOMA-MEC systems. In: 2021 13th International Conference on Communication Software and Networks, ICCSN 2021, Chongqing, China. 2021. p. [24–28. doi: 10.1109/ICCSN52437.2021.9463665](https://doi.org/10.1109/ICCSN52437.2021.9463665) 

- [23] Abuajwa O, Mitani S. Dynamic resource allocation for energy-efficient downlink noma systems in 5G networks. Heliyon. 2024;10(9). doi: [10.1016/j.heliyon.2024.e29956](https://doi.org/10.1016/j.heliyon.2024.e29956) 

- [24] Mostafa S, Sung CW, Guo Y. Joint computation and communication resource allocation with NOMA and OMA offloading for multi-server systems in F- RAN. IEEE Access. 2022;10:24 456–24 466. doi: 10.1109/ACCESS.2022.31 52531 

- [25] Pan Y, Chen M, Yang Z, et al. Energy-efficient NOMA-based mobile edge computing offloading. IEEE Commun Lett. 2019;23(2):310–313. doi: [10.1109/LCOMM.2018.2882846](https://doi.org/10.1109/LCOMM.2018.2882846) 

- [26] Hua M, Tian H, Lyu X, et al. Online offloading scheduling for NOMAaided MEC under partial device knowledge. IEEE Internet Things J. [2022;9(3):2227–2241. doi: 10.1109/JIOT.2021.3091849](https://doi.org/10.1109/JIOT.2021.3091849) 

- [27] Jiang H, Dai X, Xiao Z, et al. Joint task offloading and resource allocation for energy-constrained mobile edge computing. IEEE Trans Mobile Comput. 2022;69(3):1548–1564. 

- [28] Chen Y, Xu J, Wu Y, et al. Dynamic task offloading and resource allocation for noma-aided mobile edge computing: an energy efficient design. IEEE Trans [Serv Comput. 2024;17(4):1492–1503. doi: 10.1109/TSC.2024.3376240](https://doi.org/10.1109/TSC.2024.3376240) 

- [29] Du J, Sun Y, Zhang N, et al. Cost-effective task offloading in noma-enabled vehicular mobile edge computing. IEEE Syst J. 2022;17(1):928–939. doi: [10.1109/JSYST.2022.3167901](https://doi.org/10.1109/JSYST.2022.3167901) 

- [30] Yang Z, Hou J, Shikh-Bahaei M, et al. Energy efficient resource allocation for mobile-edge computation networks with NOMA. In: 2018 IEEE Globecom Workshops, GC Wkshps 2018 – Proceedings, Abu Dhabi, United Arab [Emirates. 2019. doi: 10.1109/GLOCOMW.2018.8644143](https://doi.org/10.1109/GLOCOMW.2018.8644143) 

- [31] Dat Tuong V, Phung Truong T, Tran AT, et al. Delay-sensitive task offloading for internet of things in nonorthogonal multiple access MEC networks. Int Conf ICT Converg. 2020;2020-Octob:597–599. 

- [32] Liu L, Sun B, Wu Y, et al. Latency optimization for computation offloading with hybrid NOMA-OMA transmission. IEEE Internet Things J. [2021;8(8):6677–6691. doi: 10.1109/JIOT.2021.3055510](https://doi.org/10.1109/JIOT.2021.3055510) 

- [33] Dang X-T, Le MTP, Nguyen HV, et al. Optimal user pairing approach for noma-based cell-free massive MIMO systems. IEEE Trans Vehi Technol. [2023;72(4):4751–4765. doi: 10.1109/TVT.2022.3225835](https://doi.org/10.1109/TVT.2022.3225835) 

- [34] Li Y, Li L, Fan P. Mobility-aware computation offloading and resource allocation for NOMA MEC in vehicular networks. IEEE Trans Vehi Technol. [2024;73(8):11934–11948. doi: 10.1109/TVT.2024.3375840](https://doi.org/10.1109/TVT.2024.3375840) 

- [35] Ding Z, Ng DWK, Schober R, et al. Delay minimization for NOMAMEC offloading. IEEE Signal Process Lett. 2018;25(12):1875–1879. doi: [10.1109/LSP.2018.2876019](https://doi.org/10.1109/LSP.2018.2876019) 

- [36] Liang Z, Chen H, Liu Y, et al. Data sensing and offloading in edge computing networks: TDMA or NOMA? IEEE Trans Wire Commun. 2021;21(6):1–12. [doi: 10.1109/TWC.2021.3130599](https://doi.org/10.1109/TWC.2021.3130599) 

- [37] Cheng Q, Li L, Sun Y, et al. Efficient resource allocation for NOMA-MEC system in ultra-dense network: a mean field game approach. In: 2020 IEEE International Conference on Communications Workshops, ICC Workshops 2020 – Proceedings, Dublin, Ireland. 2020. p. 0–5. doi: 10.1109/ICCWorkshops49005.2020.9145070 

- [38] Fang F, Wang K, Ding Z, et al. Energy-efficient resource allocation for NOMA-MEC networks with imperfect CSI. IEEE Trans Commun. [2021;69(5):3436–3449. doi: 10.1109/TCOMM.2021.3058964](https://doi.org/10.1109/TCOMM.2021.3058964) 

- [39] Chen Z, Zhang L, Pei Y, et al. NOMA-based multi-user mobile edge computation offloading via cooperative multi-agent deep reinforcement learning. IEEE Trans Cogn Commun Netw. 2022;8(1):350–364. doi: [10.1109/TCCN.2021.3093436](https://doi.org/10.1109/TCCN.2021.3093436) 

- [40] Yang P, Li L, Liang W, et al. Latency optimization for multi-user NOMAMEC offloading using reinforcement learning. In: 2019 28th Wireless and Optical Communications Conference, WOCC 2019 – Proceedings, no. [WOCC, Beijing, China. 2019. p. 0–4. doi: 10.1109/WOCC.2019.8770605](https://doi.org/10.1109/WOCC.2019.8770605) 

- [41] Lu B, Lin S, Fang J, et al. Learning-assisted partial offloading for dynamic NOMA-MEC systems with imperfect SIC and reconfiguration energy cost. IEEE Internet of Things Journal. 2023;10(22):20134–20148. [doi: 10.1109/JIOT.2023.3283272](https://doi.org/10.1109/JIOT.2023.3283272) 

- [42] Dat VT, Truong TP, Nguyena TV, et al. Partial computation offloading in NOMA-assisted mobile-edge computing systems using deep reinforcement learning. IEEE Internet Things J. 2021;8(17):13 196–13 208. doi: 10.1109/JI OT.2021.3064995 

- [43] Shang C, Sun Y, Luo H, et al. Computation offloading and resource allocation in NOMA-MEC: a deep reinforcement learning approach. IEEE Internet [Things J. 2023;10(17):15 464–15 476. doi: 10.1109/JIOT.2023.3264206](https://doi.org/10.1109/JIOT.2023.3264206) 

- [44] Nduwayezu M, Pham QV, Hwang WJ. Online computation offloading in NOMA-based multi-access edge computing: A deep reinforcement learning approach. [IEEE Access. 2020;8:99 098–99 109. doi: 10.1109/Access.6287639](https://doi.org/10.1109/Access.6287639) 

- [45] Kumar MH, Sharma S, Deka K, et al. RIS-assisted user pairing noma system for THz communications. In: 2023 National Conference on Communications (NCC), Guwahati, India. 2023. p. 1–6. doi: 10.1109/NCC56989.2023. 10068095 

- [46] Di B, Song L, Li Y. Sub-channel assignment, power allocation, and user scheduling for non-orthogonal multiple access networks. IEEE Trans Wire [Commun. 2016;15(11):7686–7698. doi: 10.1109/TWC.2016.2606100](https://doi.org/10.1109/TWC.2016.2606100) 

920 S. S. RANA ET AL. 

- [47] Liu D, Zhao M, Zhou W. Optimal offloading strategy in NOMA-assisted mobile edge computing. In: 2019 11th International Conference on Wireless Communications and Signal Processing, WCSP 2019, Xi’an, China. 2019. [doi: 10.1109/WCSP.2019.8927909](https://doi.org/10.1109/WCSP.2019.8927909) 

- [48] Kiani A, Ansari N. Edge computing aware NOMA for 5G networks. IEEE [Internet Things J. 2018;5(2):1299–1306. doi: 10.1109/JIOT.2018.2796542](https://doi.org/10.1109/JIOT.2018.2796542) 

- [49] Mouni NS, Reddy MP, Kumar A, et al. Enhanced user pairing and power allocation strategies for downlink noma systems with imperfections in sic. In: 2023 15th International Conference on COMmunication Systems & NETworkS (COMSNETS), Bangalore, India. 2023. p. 457–461. [doi: 10.1109/COMSNETS56262.2023.10041284](https://doi.org/10.1109/COMSNETS56262.2023.10041284) 

- [50] Chen Y, Xu J, Wu Y, et al. Dynamic task offloading and resource allocation for NOMA-aided mobile edge computing: an energy efficient design. IEEE [Trans Serv Comput. 2024;17(4):1492 –1503. doi: 10.1109/TSC.2024.3376240](https://doi.org/10.1109/TSC.2024.3376240) 

- [51] Han S, Xu X, Zhao L, et al. Joint time and power allocation for uplink cooperative non-orthogonal multiple access based massive machine-type communication network. Int J Distrib Sens Netw. 2018;14(5):1550147718778215. [doi: 10.1177/1550147718778215](https://doi.org/10.1177/1550147718778215) 

- [52] Rana SS, Verma G, Sahu OP. Effect of user mobility under Rician fading on power allocation for non-orthogonal multiple access (PA-NOMA) strategy. Int J Commun Netw Distrib Syst. 2023;30(1):70–84. doi: 10.1504/IJCNDS.2024.135081 

