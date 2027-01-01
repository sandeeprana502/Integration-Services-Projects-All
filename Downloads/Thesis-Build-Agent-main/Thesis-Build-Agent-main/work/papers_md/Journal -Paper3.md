International Journal of Wireless Information Networks (2024) 31:29–36 https://doi.org/10.1007/s10776-024-00614-4 



## **Machine Learning Based Improved User‑Pairing and Power Allocation with Imperfect‑Successive Interference Cancellation for Downlink NOMA‑UAV System** 

###### **Sandeep Singh Rana**<sup>**1**</sup> **· Gaurav Verma**<sup>**1**</sup> **· O. P. Sahu**<sup>**1**</sup> 

Received: 5 February 2022 / Revised: 31 July 2023 / Accepted: 30 December 2023 / Published online: 21 January 2024 © The Author(s), under exclusive licence to Springer Science+Business Media, LLC, part of Springer Nature 2024 

###### **Abstract** 

Non-orthogonal multiple access-unmanned aerial vehicles (NOMA-UAV) are the enabling technologies for 5G network in increasing the spectral efficiency as well as enhancing the computing capability for the massive machine type communication (mMTC) devices. To support mMTC devices, machine learning (ML) based algorithms can efficiently exploit the user pairing (UP) scheme for NOMA-UAV system. In this paper, we have proposed an improved user pairing (IUP) scheme using k-mean clustering algorithm and derived the lower and/or upper bound conditions on power allocation coefficient under imperfect successive interference cancellation (Im-SIC). The objective of the proposed scheme is to maximize the system sum-rate capacity under the minimum transmission rate constraints and total remaining UAV transmission power. Based on the user distance from the base station and channel condition of the users, a hybrid approach (where paired users utilize the NOMA technique and unpaired users will utilize the OMA technique) is used to maximize the system throughput for a NOMA-UAV system. Simulation results reveals that the proposed user pairing scheme achieve the high spectral efficiency and ensure good fairness among users compare to the other user pairing schemes such as Near-Far (NF), Near-Median (NM) and Random user pairing schemes. 

**Keywords** Imperfect successive interference cancellation (Im-SIC) · k-mean clustering · NOMA · Power allocation · User pairing 

#### **1 Introduction** 

Due to the economical and quick deployment, unmanned aerial vehicles (UAV) has been widely used in critical wireless applications such as in emergency natural disaster services, underground operations, global positioning system etc. It was expected that there will be 130 million devices by the end of 2030, which generate a huge amount of data and information that need to be processed, stored and transmit [1, 2]. To provide the communication services to large number of devices, UAV can serve as a flying base station or access point. However, UAV placement is an important challenging task to serves these large number of devices [3]. In paper [4], authors determined the 3D deployment of 

> * Sandeep Singh Rana sandeep_61900114@nitkkr.ac.in 

> 1 Electronics and Communication Department, National Institute of Technology, Kurukshetra 136119, India 

multiple UAV using circle packing theory to maximize the coverage area under minimum transmit power constraint. The optimal altitude and location of UAV must be adjusted based on the beamwidth and coverage area requirements. In [5], authors have jointly optimized the UAV 3D placements, transmit power, and cloud resources to maximize the energy efficiency and minimizing the cost associated with serving the IoT ground based smart devices (ISDs). 

To support the massive connectivity, the services offered by  5<sup>th</sup> generation communication system paved the way to support mMTC or massive IoTs in which non-orthogonal multiple access (NOMA) is the key techniques [2]. In NOMA, multiple users can access the same resource block at the same time. NOMA can be categorized into: powerdomain and code-domain. In power domain, different power is allocated to user to differentiate among users according to their channel conditions whereas in code domain, users are distinguished according to their spreading code allocated to them. In [6], authors discussed the implementation issues, research challenges and their potential solutions for future 

Vol.:(0123456789) 

International Journal of Wireless Information Networks (2024) 31:29–36 

30 

research directions. A unified model for uplink and downlink transmission including MIMO and cooperative communication is discussed in overview of comprehensive literature survey [7]. In [8], authors have proposed a massive MIMONOMA with receiver antenna selection (RAS) approach for an uplink channel with an aims to increase the number of connected devices, user fairness, and overall sum-rate capacity. Furthermore, a three sub-optimal user clustering, RAS approach and power allocation algorithms are proposed to maximize the sum-rate capacity under receiver power constraints and minimum rate requirements of the user. In [9], authors have derived the connection outage probabilities (COP) expression for power domain and code domain NOMA taking imperfect SIC and perfect SIC into consideration and obtain the diversity orders. 

##### **1.1  Related Work** 

The user mobility issues associated with the clustering techniques are addressed in [10] and proposed a re-clustering method (arbitrary, one-by-one and simultaneous) to improve the resource utilization and lowering signaling loads. In [11, 12] , authors proposed an efficient heuristic algorithm to solve the optimization problem by jointly optimizing the user clustering and resource allocation for MTC devices for a NB-IoT system. A low complexity novel artificial neural network (ANN) based user clustering approach is proposed by authors in [13] by exploiting the transmitting power, channel gain features and user cluster information. In [14], author has focused on optimizing the user clustering and power allocation problem under a service rate constraint by proposing a quality balanced clustering approach where goal is to maximize the total sum rate capacity. Under minimum rate constraint, the user clustering optimization based on genetic algorithm is proposed to maximize the system throughput in multi-user hybrid NOMA scenario [15]. In [16], authors proposed a dynamic cooperative framework for IoT device clustering problem to reduce the system complexity and delay for the IoT devices. Then introduce a Nash bargaining solution (NBS) to solve the power allocation problem in each cluster. To investigate the sum-rate maximization problem in millimeter-wave NOMA system, authors have proposed a K-means based on-line user clustering algorithm to reduce the computational complexity of a non-linear programming problem [17]. Furthermore, optimal power allocation policy is exploited by using the successive decoding features. A resource allocation optimization problem for D2D Communication underlaying MIMO-NOMA cellular network system model is proposed in [18]. However, tackling the optimizing cluster size and D2D pairing within cluster are still the challenging task. In this regard, the unsupervised based machine learning algorithm helps us to determine the optimized cluster size and 

pairing within the clusters. An enhanced K-means clustering algorithm is proposed where each strong channel gain device is selected as a cluster head to enhance the network sum throughput. In [19], authors use the K-mean clustering algorithm to overcome the congestion problem and Q-learning algorithm to select conflict-free slot assignment for MTC devices. To enhance the spectral efficiency of a Massive MIMO-NOMA system, a user pairing and pair scheduling algorithm is proposed in [20]. An interference cancellation combining (ICC) matrix is also designed to suppress the inter-pair interference. A novel and less complex adaptivegeometric distribution (AGD) are proposed to optimized the problem of energy efficiency and resource allocation problem in UAV-assisted full duplex FD-NOMA. The optimization problem is divided into sub-problem of optimal power allocation and UAV placement using Dinkelbach algorithm with successive convex approximation (SCA) and particle-swarm optimization (PSO) respectively [21]. The number of UAV, their 3D placements, and the user association are optimized in [22]. Furthermore, user scheduling is optimized by applying successive convex approximation (SCA) algorithm. In [23], authors have jointly optimized the user pairing, power allocation, and UAV placement for two user (one NOMA pair) in UAV based wireless network. An efficient user pairing algorithm using laser chaos based on Multi-Armed-Bandit (MAB) algorithm is proposed in [24]. A sub-optimal pairing algorithm with polynomial time complexity in an uplink NOMA system with generalized to multi-antenna users [25]. In paper [26], authors have proposed an Adaptive user pairing scheme to serve the unpaired node for uplink NOMA system. To enhance the system radio capacity, a distributed NOMA user pairing scheme is proposed to exploit intergroup gap [27]. Furthermore [28], an analytical expression for a minimum pairing distance (MDNOMA) scheme is also proposed to promote the massive connectivity in NOMA system. In presence of imperfect SIC [29], an adaptive user pairing (A-UP) algorithm is proposed to maximize the achievable sum rate (ASR). A NOMA-UAV based mobile decode and forward (DF) relaying system is introduced in [30] to improve the system reliability. In addition to this, machine learning based user pairing can further improve the reliability, user fairness and achievable sum rate capacity of a NOMA-UAV system. In this paper, we proposed an improved user pairing (IUP) scheme using k-mean clustering algorithm and lower or upper bound conditions on power allocation coefficients in presence of Im-SIC for a NOMA-UAV system. 

The main contributions are summarized as follows: 

1. The achievable sum rate capacity of NOMA-UAV system in presence of Im-SIC are investigated by jointly optimizing the user pairing and power allocation strategy. 

International Journal of Wireless Information Networks (2024) 31:29–36 

31 

2. We proposed a novel improved user pairing (IUP) scheme using k-mean unsupervised machine learning algorithm considering the minimum rate constraints for the far (or weak) user within the pair. 

3. In presence of Im-SIC, the lower and upper bound condition has been derived to determine the power allocation coefficient by considering the fact that UAV (or flying base station) station have limited power constraints. 

The rest of this paper is organized as follows. In Section II, the system model and proposed an improved user pairing (IUP) scheme using k-mean unsupervised machine learning algorithm in NOMA-UAV system. Simulation results are discussed in Section III followed by conclusions in section IV. 

#### **2  System Model and Downlink NOMA‑UAV System** 

##### **2.1  System Model** 

Consider a downlink NOMA-UAV system in which N multiple users are connected to base station through a UAV (or flying base station) as depicted in Fig. 1. The coordinates for N users, base station and UAV located at an altitude (H) is given as ( _xN_ , _yN_ ) , ( _xb_ , _yb_ ) ,and ( _xu_ , _yu_ ) respectively. All the users are equipped with single antenna and UAV has two antennas where each antenna is used for transmitting to the base station and users respectively. Here, we assume that UAV already the information of the users connected to it. Considering 2 users pairing system, there are P < N/2 pairs or clusters. It is not necessary that all users should pair with each other (i.e., as in case of odd number of users). The total transmit power of the UAV is denoted by _PT_ . The total bandwidth  (BT) is divided into among k pairs is given by B 



<!-- Start of picture text -->
=  BT ∕ P  . In  p th  pair, the received signal at the near (or strong)<br>user  (Us, p) and far (or weak) user  (Uw, p) is<br>ys , p =  hs , p ( √ 훼w , pPt , pxw , p  + √ (1 − 훼w , p ) Pt , pxs , p ) +  휂s (1)<br>New.<br>yw , p =  hw , p ( √ 훼w , pPt , pxw , p  + √ (1 − 훼w , p ) Pt , pxs , p ) +  휂w (2)<br>Where  휂i  is the gaussian noise with zero mean and  휎 2<br>noise variance,  훼i , p  is the fraction of power allocated to the<br>weak user,  hi , p = √ 훽i , pgi , p   is the channel gain between the  i th<br>user in  p th  pair  (Ui, p) and UAV where  gi , p  is the small scale<br>fading factor for a rayleigh fading channel and  훽i , p  is large<br>scale fading coefficient which is given a<br><!-- End of picture text -->



<!-- Start of picture text -->
훽o<br>훽i , p =<br>(3)<br>+ H 2<br>[ ( xu  − xi , p )2 + ( yu  − yi , p )2 ] − 휗 ∕2<br><!-- End of picture text -->

where _훽o_ is the channel power gain at 1 meter and _휗_ is power loss exponents. _훼i_ , _kPt_ , _k_ and _xi_ , _k_ represent the transmitted power and signal of the  i<sup>th</sup> user in  p<sup>th</sup> pair respectively. Therefore [29, 31], individual achievable sum-rate of strong and weak user in  p<sup>th</sup> pair is given by 



<!-- Start of picture text -->
(1 − 훼w , p )| hs , p | 2 휌<br>Rs , p =  B log2(1 + ) (4)<br>휉 ( 훼w , p )| hs , p | 2 휌 + 1<br>( 훼w , p )| hw , p | 2 휌<br>Rw , p =  B log2(1 + ) (5)<br>(1 − 훼w , p )| hw , p | 2 휌 + 1<br>Where  휌  =  Pt , k ∕ 휎 2  is the transmitted signal to noise power,<br>휉 휖 [0, 1] is the interference (or error propagation) generated<br>due to the Im-SIC by the weak user. At  휉 = 0 , there is no<br>interference from the weak user i.e., perfect SIC.<br><!-- End of picture text -->

Hence, the total optimization problem for achieving the maximize sum-rate capacity of the NOMA-UAV system can be formulated as: 



<!-- Start of picture text -->
里<br>UAV<br>user-5<br>user<br>user-3<br>user7 yser-4<br>Base Station user-1<br>user-2<br><!-- End of picture text -->

**Fig. 1** Proposed model 



<!-- Start of picture text -->
max ( Rs , p  +  Rw , p )<br>0≤ p ≤ P<br>Subject to C1:  훼s , p  +  훼w , p  = 1<br>C2:  Rw , p ≥ Rmin<br><!-- End of picture text -->



<!-- Start of picture text -->
C3 ∶ ∑ ( 훼s , p  +  훼w , p ) Pt , p =  Pt (6)<br>0≤ p ≤ P<br><!-- End of picture text -->

Where constraint C1 ensures that total power is allocated to each user pair, constraints C2 ensure that weak user will attain at least minimum rate constraint, and C3 ensures that total power allocated to all the user pairs is equal to the UAV transmit power ( _Pt_ ) [32]. 

The lower and upper bound conditions on the power allocation coefficient for a downlink NOMA system can 

# <u>2Springer</u> 

International Journal of Wireless Information Networks (2024) 31:29–36 

32 

be derived based on the minimum rate constraints (i.e., _RNOMA_ ≥ _Rmin_ ). Therefore, lower bound conditions for the weak user can be determined using 



<!-- Start of picture text -->
( 훼w , p )| hw , p | 2 휌<br>B log2(1 + ) ≥ Rmin (7)<br>(1 − 훼w , p )| hw , p | 2 휌 + 1<br><!-- End of picture text -->

After rearranging the terms and determining the lower bound conditions for _훼w_ , _p_ coefficient according to the (5) conditions is given as: 



<!-- Start of picture text -->
(2 Rmin ∕ B − 1)(| hw , p | 2 휌 + 1)<br>훼w , p ≥ (8)<br>| hw , p | 2 휌 (1 + (2 Rmin ∕ B − 1))<br><!-- End of picture text -->

The upper bound condition for the strong user _훼s_ , _p_ = 1 - _훼w_ , _p_ can be determined using (4): 



<!-- Start of picture text -->
(1 − 훼w , p )| hs , p | 2 휌<br>B log2(1 + ) ≥ Rmin (9)<br>휉 ( 훼w , p )| hs , p | 2 휌 + 1<br><!-- End of picture text -->

After rewriting the above equation, we get 



<!-- Start of picture text -->
(2 Rmin ∕ B − 1)(1 + | hw , p | 2 𝜌𝜉 )<br>𝛼s , p = 1 − 𝛼w , p < (10)<br>| hw , p | 2 𝜌 (1 +  𝜉 (2 Rmin ∕ B − 1))<br><!-- End of picture text -->

The equation (8) shows the impact of channel condition and minimum rate constraints on the lower bound conditions of weak users whereas equation (10) signify the impact of channel condition, Im-SIC and minimum rate constraints on upper bound conditions of strong users. Users have to satisfy the lower and upper bound conditions so that we can successfully decode the transmitted bits and reduce the bit error rate for the paired users. 

##### **2.2  User Pairing and Power Allocation Strategy** 

For user pairing problem, we proposed an improved user pairing scheme based on unsupervised k-mean clustering algorithm. In our user pairing scheme, we ensure that it is not always required to formed user pairing when the channel condition of the user is too bad or user is far away. Considering a hybrid approach, in which paired users will utilize the benefits of NOMA and un-paired users will utilize the benefits of OMA to improve the overall achievable sum-rate. Our user pairing scheme is different from the conventional other power allocation schemes such as Near-Far (NF-UP), Near-Mid (NM-UP), Random-UP or k-mean user pairing (k-mean UP) schemes as well as a hybrid approach to maximize the benefits of two different wireless techniques. In NF-UP, near user is paired with far users whereas in NM-UP, users are divided into two groups and best of both groups are paired. In RandomUP, users are paired randomly without taking care of user 



<!-- Start of picture text -->
Initialization of Users<br>Implement<br>k-mean Clustering Algorithm<br>中<br>Yes<br>Is 1-user present<br>per cluster?<br>No<br>Now, Form 2-NOMA No<br>Users per cluster. If formed?<br>OMA User<br>Yes<br>Power Allocation Under Minimum Allocate total cluster power<br>rate constraints in each NOMA to the OMA users<br>Paired<br>Evaluate performance parameters under minimum rate constraints and<br>total transmit power constraints<br><!-- End of picture text -->

**Fig. 2** Flowchart of implementation process for improved user paring (IUP) and power allocation strategy. 

distance from the base station or channel conditions of the paired users. The k-mean algorithm is the simplex way of determining the clusters based on the distance of users from initial centroid position of the cluster. 

With each iteration, it updates the centroids position and allocate the users to the same or another cluster based on the minimum squared distance between each user and centroid position. Iteration will stop as soon as convergence of centroids take place. The goal of k-mean algorithm is to assign the users to a cluster such that sum of the squared distance between the users and the cluster centroid is minimum. 

Figure 2 shows the implementation process for improved user pairing (IUP) using k-mean clustering algorithm and power allocation among the paired and unpaired users. In k-mean clustering, first centroid is selected from the random user points. Let _휇k_ is the initial centroids position and D(dn, _휇_ 1 ) is the distance between the _휇_ 1 and n observation. The selection of the next centroid _휇k_ position is based on probability given by equation [33, 34] 



<!-- Start of picture text -->
D(d n ,  휇k ) 2<br>(11)<br>∑ dh ∈ 휇K D( dh ,  휇k )<br><!-- End of picture text -->

Where _휇K_ is the set of all observations closest to centroid _휇k_ and _dn_ belongs to _휇K_ . This step is repeated until all the centroids’ positions are calculated. 

Now, the new centroid positions of _di_ cluster is given by 

### ~~Sp~~ ringer 

International Journal of Wireless Information Networks (2024) 31:29–36 

33 



<!-- Start of picture text -->
1<br>휇k = | Ck | ∑ dj (12)<br>j ∈| Ck |<br><!-- End of picture text -->

After calculating the centroid position, the users are allocated to the nearest centroid. 

The goal of the updating the new centroid positions for each cluster is to minimized the square error function E[C] which can be represented as 



<!-- Start of picture text -->
N K<br>min(E[ C ]) = ∑ ∑ wij (|| di  − 휇k ||) 2 (13)<br>i =1 j =1<br><!-- End of picture text -->

**Table 1** Simulation parameters 

|Parameters|Value|
|---|---|
|Users|10:10:100|
|Carrier frequency|9 GHz|
|Bandwidth|20 MHz|
|Noise density|-174 dBm/Hz|
|Total transmit power|46 dBm|
|Message length|1e3|
|Minimum transmission rate|0.5 Mbps|
|Path loss model|Rayleigh fading model|
|Cell radius|500m|



where _wij_ =1 when user point _di_ belongs to cluster j, otherwise _wij_ =0. 

To determine how to assign the user point to a particular cluster, we have to minimized the above problem by differentiating w.r.t. _wij_ that is: 



<!-- Start of picture text -->
N K<br>휕E<br>=<br>∑ ∑ (|| di  − 휇k ||) 2 (14)<br>휕wij i =1 j =1<br><!-- End of picture text -->

which implies that E[C] is minimized, if the assignment of the user point to the nearest cluster is determined by sum of squared distance from the cluster centroid. This can be written as 



<!-- Start of picture text -->
1,  k  =  argmin (|| di  − 휇k ||) 2<br>wij = (15)<br>{ 0,  otherwise<br><!-- End of picture text -->

After assigning all the users to its nearest cluster and compute the new updated centroid position. The calculation of assignment of the users to the clusters and updated centroid position will continue until the convergence of centroids take place (i.e., when the position of the centroids with the previous iteration and current iteration remains same). 

After determining the paired (NOMA) users and unpaired (OMA) users, we determine the lower and upper bound conditions for power allocating coefficients on weak users and strong users respectively. This helps us to satisfy the minimum rate constraints as well as in improving the achievable sum-rate for the NOMA-UAV system. 

#### **3  Simulation Results** 

In this section, we evaluate the performance of our proposed work using the MATLAB 2021a Simulator. The users are randomly distributed within the cell radius (R=500m) with base station at C (0, 0) and UAV at U  (xu,  yu). Unless otherwise specified, the simulation parameters used are shown below in table 1. 

For comparison purposes, we have compared our results with the other user pairing (NF-UP, NM-UP, 



<!-- Start of picture text -->
10<br>NF-UP α- 0.25, αw- 0.75, ξ - 0.01 D<br>9 NM-UP αs- 0.25, α- 0.75, ξ - 0.01<br>Random-UP αs- 0.25, αw- 0.75, ξ - 0.01<br>8 k-mean UP αs- 0.25, α- 0.75, ξ - 0.01<br>Proposed IUP α- 0.25, α- 0.75, ξ - 0.01<br>7 Proposed IUP α- 0.25, α- 0.75, ξ - 0<br>5<br>Sum rate (in Mbps)<br>4<br>20 10 20 30 40 50<br>Transmit Power (in dBm)<br><!-- End of picture text -->

**Fig. 3** Achievable sum-rate v/s increase in transmit power with fixed power allocation scheme and fixed number of 20-users. 

Random-UP, k-mean UP) schemes. First, we evaluate the performance of proposed user pairing scheme using fixed number of 20 users and fixed power allocation coefficient ( _훼s_ = 0.25 _and훼w_ = 0.75) as shown in Fig. 3. Initially, with low transmit power, our proposed user pairing scheme performance is poorer than the other user pairing schemes but with increase in transmission power our proposed user scheme performs better than the other user pairing schemes. This is due to the large portion of power is allocated to the unpaired OMA users which overall contributed to increase sum-rate capacity. For Im-SIC, with increase in transmit power from 0 dBm to 50 dBm achievable sum-rate increased by 106.15% compare to 9.17 % and 9.16% for NF and NM respectively. Fig. 4 illustrate the variation of number of users with the fixed transmit power (46 dBm). As the number of users increase, sum-rate decreases exponentially. Our proposed user pairing performs better other pairing schemes. This is due to the fact that as the number of users increases, our proposed schemes make more combinations of paired 

~~Sp~~ ringer 

International Journal of Wireless Information Networks (2024) 31:29–36 

34 



<!-- Start of picture text -->
NF-UP α- 0.25, α- 0.75, ξ - 0.01<br>NM-UP α - 0.25, αw- 0.75, ξ - 0.01<br>Random-UP αs- 0.25, αw- 0.75, ξ - 0.01<br>101 k-mean UP αs- 0.25, αw- 0.75, ξ - 0.01<br>Proposed IUP αs- 0.25, α- 0.75, ξ - 0.01<br>Proposed IUP αs- 0.25, α- 0.75, ξ - 0<br>0<br>0<br>Sum rate (in Mbps)<br>100<br>10 20 30 40 50 60 70 80 90 100<br>Number of Users<br>Fig. 4   Illustration of sum-rate capacity v/s variation in the number of<br>users with fixed power allocation scheme.<br>NF-UPξ- 0.01<br>NM-UPξ-0.01<br>Random-UP ξ - 0.01<br>k-mean UP ξ- 0.01<br>10{1 Proposed IUP ξ - 0Proposed IUP ξ - 0.01<br>Sum rate (in Mbps) e<br>A<br>100<br>10 20 30 40 50 60 70 80 90 100<br>Number of Users<br><!-- End of picture text -->

**Fig. 4** Illustration of sum-rate capacity v/s variation in the number of users with fixed power allocation scheme. 

**Fig. 5** Achievable sum-rate capacity v/s increase in number of users with power allocation due to the lower bound conditions. 

NOMA users and unpaired OMA users. As equal power is allocated to each user pairs, unpaired users (i.e., OMA users) contribute more to increase in overall sum-rate capacity. 

Figures 5 and 6 shows the performance analysis due to the lower and upper bound conditions on the weak users and strong users respectively. The proposed user pairing scheme and power allocation coefficients based on lower and upper bound conditions further improve the NOMAUAV system as compare to the other user pairing schemes. For _휉_ = 0.01 and 10 users, performance improvement due to the lower bound power allocation coefficients of weak user on various user pairing schemes are -0.83%, 3.19%, 



<!-- Start of picture text -->
NF-UPξ- 0.01<br>NM-UPξ- 0.01<br>Random-UP ξ - 0.01<br>k-mean UP ξ - 0.01<br>Proposed IUP ξ - 0.01<br>Proposed IUP ξ - 0.05<br>Proposed IUP ξ - 1<br>Proposed IUP ξ - 0<br>Sum rate (in Mbps)<br>100<br>10 20 30 40 50 60 70 80 90 100<br>Number of Users<br><!-- End of picture text -->

**Fig. 6** Achievable sum-rate capacity v/s increase in number of users with power allocation due to the upper bound conditions **.** 

-8.96%, 6.15% and 3.79% respectively whereas for 100 users, the performance improvement due to the power allocation coefficients over the various user pairing schemes are 3.53%, 7.44%, 7.60%, 4.91% and 1.50% respectively. 

Even though, in our proposed user pairing schemes performance improvement is less than the other user pairing schemes yet it has higher overall sum-rate in case of both 10 users and 100 users. Considering the upper bound power allocation coefficients on the strong user, the performance improvement due to the power allocation coefficient is more compare to the fixed power allocation coefficients. For _휉_ = 0.01 and 10 users, performance improvement due to upper bound power allocation coefficients are 84.86%, 84.03%, 94.26%, 70.59% and 90.60% respectively whereas for 100 users, the improvements are 43.54%, 47.61%, 48.15%, 38.84% and 11.69% respectively. It is also analysed that the impact of increased Im-SIC on strong user cannot be neglected while calculating the overall sum-rate capacity. The effect of increase in minimum rate constraints for weak user is shown in Fig. 7. 

With the increase in minimum rate constraints, there is decrease in achievable sum-rate of the NOMA-UAV system with the increase in the number of users. As the number of users increase, less power is allocated to each user pairs. Furthermore, with the increase in minimum rate constraints, more power is allocated to the weak user. Hence, overall sum-rate decrease exponentially. It is also important to consider the impact of Im-SIC as well as minimum rate constraints for strong user and weak user 

~~Sp~~ ringer 

International Journal of Wireless Information Networks (2024) 31:29–36 

35 



<!-- Start of picture text -->
-k-mean UP Rmin -0.5 Mbps, ξ - 0.01<br>Proposed IUP Rmin  - 0.5 Mbps, ξ - 0.01<br>Proposed IUP R min - 1 Mbps, ξ - 0.01<br>Proposed IUP Rmin n - 2 Mbps, ξ - 0.01<br>Proposed IUP Rmin - 4 Mbps, ξ - 0.01<br>Sum rate (in Mbps)<br>100<br>10 20 30 40 50 60 70 80 90 100<br>Number of Users<br><!-- End of picture text -->

**Fig. 7** Shows the impact of minimum rate constraints on the sum-rate capacity v/s increase number of users. 

respectively while calculating the overall NOMA-UAV system. 

#### **4  Conclusion** 

In this paper, we have proposed a hybrid approach for user pairing problem using k-mean unsupervised clustering algorithm and derived the lower and upper bound conditions for weak and strong users respectively. To improve the higher achievable sum-rate, it is not necessary that all users should follow the user pairing approach. Using a hybrid approach, we can achieve higher sum-rate capacity and improve the NOMA-UAV system performance. In future, we will derive the similar lower and upper bound conditions for uplink NOMA as well as in cooperative NOMA system. We will further extend our work to minimize the bit error rate and outage probability in presence of Im-SIC for the NOMAUAV system. 

**Funding** This research work is not funded by any external organization or institution. 

##### **Declarations** 

**Conflict of interest** The authors declare no conflict of interest. 

#### **References** 

1. Y. Liu, W. Yi, Z. Ding, X. Liu, O. Dobre, and N. Al-Dhahir, Developing NOMA to next generation multiple access (NGMA): Future vision and research opportunities. Mar. 2021, [Online]. [Available: http:// arxiv. org/ abs/ 2103. 02334.](http://arxiv.org/abs/2103.02334) 

2. L. Wang et al., Application of non-orthogonal multiple access for iot in food traceability system. _Proc. 2019 IEEE 4th Adv. Inf. Technol. Electron. Autom. Control Conf. IAEAC 2019_ , no. Iaeac, [pp. 104–109, 2019, doi: https:// doi. org/ 10. 1109/ IAEAC 47372.](https://doi.org/10.1109/IAEAC47372.2019.8997818) [2019. 89978 18.](https://doi.org/10.1109/IAEAC47372.2019.8997818) 

3. X. Liu, et al., Placement and power allocation for NOMA-UAV networks, _IEEE Wireless Commununications Letters_ , Vol. 8, No. 3, pp. 965–968, 2019. 

4. M. Mozaffari, W. Saad, M. Bennis and M. Debbah, Efficient deployment of multiple unmanned aerial vehicles for optimal wireless coverage, _IEEE Communications Letters_ , Vol. 20, No. 8, pp. 1647–1650, 2016. 

5. N. Nouri, J. Abouei, A. R. Sepasian, M. Jaseemuddin, A. Anpalagan, and K. N. Plataniotis, 3D multi-UAV placement and resource allocation for energy-efficient IoT communication. _IEEE Internet Things Journal_ , Vol. 4662, No. c, pp. 1–18, 2021. 

6. S. M. R. Islam, N. Avazov, O. A. Dobre and K. S. Kwak, Powerdomain non-orthogonal multiple access (NOMA) in 5g systems: potentials and challenges, _IEEE Communication Survey Tutorials_ , Vol. 19, No. 2, pp. 721–742, 2017. 

7. O. Kucur, G. Karabulut Kurt, M. Z. Shakir, and I. S. Ansari, A tutorial on nonorthogonal multiple access for 5G and beyond. _Wireless Communications and Mobile Computing_ , Vol. 2018, 2018. 

8. W. A. Al-Hussaibi and F. H. Ali, Efficient user clustering, receive antenna selection, and power allocation algorithms for massive MIMO-NOMA systems, _IEEE Access_ , Vol. 7, pp. 31865–31882, 2019. 

9. X. Yue, Z. Qin, Y. Liu, S. Kang, and Y. Chen, A unified framework for non-orthogonal multiple access. Vol. 66, No. 11, pp. 5346–5359, 2018. 

10. M. K. Naeem, R. Abozariba, M. Asaduzzaman, and M. Patwary, Towards the Mobility Issues of 5G-NOMA through User Dissociation and Re-association Control. _Proc. - 21st IEEE Int. Symp. a World Wireless, Mob. Multimed. Networks, WoWMoM 2020_ , pp. 427–432, 2020. 

11. A. Shahini and N. Ansari, NOMA aided narrowband IoT for machine type communications with user clustering, _IEEE Internet Things Journal_ , Vol. 6, No. 4, pp. 7183–7191, 2019. 

12. L. P. Qian, A. Feng, Y. Huang, Y. Wu, B. Ji and Z. Shi, Optimal SIC ordering and computation resource allocation in MECaware NOMA NB-IoT networks, _IEEE Internet Things Journal_ , Vol. 6, No. 2, pp. 2806–2816, 2019. 

13. S. Prabha Kumaresan, C. K. Tan, and Y. H. Ng, Efficient user clustering using a low-complexity artificial neural network (ANN) for 5G NOMA systems. _IEEE Access_ , Vol. 8, pp. 179307–179316, 2020. 

14. Y. R. Tsai and H. A. Wei, Quality-balanced user clustering schemes for non-orthogonal multiple access systems, _IEEE Communications Letters_ , Vol. 22, No. 1, pp. 113–116, 2018. 

15. H. You, Z. Pan, N. Liu and X. You, User clustering scheme for downlink hybrid NOMA systems based on genetic algorithm, _IEEE Access_ , Vol. 8, pp. 129461–129468, 2020. 

16. X. Shao, C. Yang, D. Chen, N. Zhao, and F. Richard Yu, Dynamic IoT device clustering and energy management with hybrid NOMA systems. _IEEE Transactions on Industrial Informatics_ , Vol. 14, No. 10, pp. 4622–4630, 2018. 

17. J. Cui, Z. Ding, P. Fan and N. Al-Dhahir, Unsupervised machine learning-based user clustering in millimeter-Wave-NOMA systems, _IEEE Transactions on Wireless Communications_ , Vol. 17, No. 11, pp. 7425–7440, 2018. 

18. S. Solaiman, L. Nassef and E. Fadel, User clustering and optimized power allocation for D2D communications at mmWave underlaying MIMO-NOMA cellular networks, _IEEE Access_ , Vol. 9, pp. 57726–57742, 2021. 

<u>2Springer</u> 

International Journal of Wireless Information Networks (2024) 31:29–36 

36 

19. F. Hussain, A. Anpalagan, A. S. Khwaja, and M. Naeem, Resource allocation and congestion control in clustered M2M communication using Q-learning. _Transactions on Emerging Telecommunications Technology_ , Vol. 28, No. 4, 2017. 

20. X. Chen, F. K. Gong, G. Li, H. Zhang and P. Song, User pairing and pair scheduling in massive MIMO-NOMA systems, _IEEE Communications Letters_ , Vol. 22, No. 4, pp. 788–791, 2018. 

21. M. Katwe, K. Singh, P. K. Sharma, and C.-P. Li, Energy efficiency maximization for UAV-assisted full-duplex NOMA system: user clustering and resource allocation. _IEEE Transactions on Green Communication Networks_ , Vol. 2400, No. c, pp. 1–1, 2021. 

22. N. Nouri, F. Fazel, J. Abouei and K. Plataniotis, Multi-UAV placement and user association in uplink MIMO ultra-dense wireless networks, _IEEE Transactions on Mobile Computing_ , Vol. 1233, pp. 1–18, 2021. 

23. M. T. Nguyen and L. B. Le, NOMA user pairing and UAV placement in UAV-based wireless networks. _IEEE International Conference on Communications_ , Vol. 2019, pp. 0–5, 2019. 

24. Z. Duan, N. Okada, A. Li, M. Naruse, N. Chauvet, and M. Hasegawa, High-speed optimization of user pairing in NOMA system using laser chaos based MAB algorithm. _3rd Int. Conf. Artif. Intell. Inf. Commun. ICAIIC 2021_ , pp. 73–77, 2021. 

25. M. A. Sedaghat and R. R. Muller, On user pairing in uplink NOMA, _IEEE Transactions on Wireless Communications_ , Vol. 17, No. 5, pp. 3474–3486, 2018. 

26. A. Rauniyar, P. Engelstad, and O. N. Osterbo, An adaptive user pairing strategy for uplink non-orthogonal multiple access. _IEEE Int. Symp. Pers. Indoor Mob. Radio Commun. PIMRC_ , Vol. 2020Augus, pp. 0–6, 2020. 

27. S. Mounchili and S. Hamouda, New user grouping scheme for better user pairing in NOMA systems. _2020 Int. Wirel. Commun. Mob. Comput. IWCMC 2020_ , pp. 820–825, 2020. 

28. S. Mounchili and S. Hamouda, Pairing distance resolution and power control for massive connectivity improvement in NOMA systems, _IEEE Transactions on Vehicular Technology_ , Vol. 69, No. 4, pp. 4093–4103, 2020. 

29. N. S. Mouni, A. Kumar and P. K. Upadhyay, Adaptive user pairing for NOMA systems with imperfect SIC, _IEEE Wireless Communications Letters_ , Vol. 10, No. 7, pp. 1547–1551, 2021. 

30. L. Wang, B. Hu, S. Chen and J. Cui, UAV-enabled reliable mobile relaying based on downlink NOMA, _IEEE Access_ , Vol. 8, pp. 25237–25248, 2020. 

31. S. Thapliyal, R. Pandey and C. Charan, NOMA-based UAV system under finite blocklength regime with analysis in Rician fading channel, _Digital Signal Processing-A Review Journal_ , Vol. 120, pp. 1–15, 2022. 

32. S. Riaz, F. A. Khan, S. Saleem and Q. Z. Ahmed, Reducing the mutual outage probability of cooperative non-orthogonal multiple access, _IEEE Transactions on Vehicular Technology_ , Vol. 69, No. 12, pp. 16207–16212, 2020. 

33. D. Arthur, and S. Vassilvitskii, k-means ++ : the advantages of careful seeding. _SODA ’07 Proc. eighteenth Annu. ACM-SIAM Symp. Discret. algorithms_ , pp. 1027–1035, 2007. 

34. S. P. Lloyd, Least squares quantization in PCM, _IEEE Transactions on Information Theory_ , Vol. 28, No. 2, pp. 129–137, 1982. 

**Publisher's Note** Springer Nature remains neutral with regard to jurisdictional claims in published maps and institutional affiliations. 

Springer Nature or its licensor (e.g. a society or other partner) holds exclusive rights to this article under a publishing agreement with the author(s) or other rightsholder(s); author self-archiving of the accepted manuscript version of this article is solely governed by the terms of such publishing agreement and applicable law. 

**Sandeep Singh Rana is a Ph. D.** research scholar in Department of Electronics and Communication Engineering, National Institute of Technology Kurukshetra, India. He received his Bachelor of Technology (B. Tech) Degree in 2013 from Vaish college of engineering, Rohtak and Master of Technology (M. Tech) Degree in 2017 from Deen bandhu chhoturam university of science and technology, Murthal, Haryana. He has also worked as a junior research fellow in Indira Gandhi center of atomic research, kalpakkam, Tamilnadu. His area of interests is wireless communication, wireless sensor network and digital communication etc. 

**Gaurav Verma** is working as an Assistant Professor in the Department of Electronics and Communication Engineering, National Institute of Technology Kurukshetra, India. He received his M. Tech Degree (Master of Technology) in Communication Systems from National Institute of Technology, Tiruchirappalli (NITT), in 2012, and B. Tech (Bachelor of Technology) degree in Electronics and Communication Engineering from National Institute of Technology Raipur (NITRR), in 2010. He has completed his Ph.D. degree from National Institute of Technology Kurukshetra. He has more than 35 research papers in various reputed International/National journals and conferences. His Research interests include Cognitive Radio, Wireless Networking, Wireless Communications and Next generation of communication systems. 

**O.P. Sahu** is presently working as a Professor in the Department of Electronics and Communication Engineering, National Institute of Technology Kurukshetra, India. He received his Bachelor of Engineering (B.E.) degree in 1989 from Government Engineering College (GEC) Jabalpur, and Master of Technology (M. Tech) and Ph.D. degree from Kurukshetra University Kurukshetra (KUK), in 1999 and 2005, respectively. He joined National Institute of Technology Kurukshetra (then REC) as a Lecturer 



in 1991 in the Department of Electronics and Communication Engineering, and was promoted as an Assistant Professor in 1999, an Associate Professor in 2006 and finally reached to the level of Professor in 2009. He has published more than 60 research papers in the refereed Journals and more than 20 articles in International/National Conferences. His research interests include Signals and Systems, Digital Signal Processing, Cognitive Radio and Digital Communications etc. 

