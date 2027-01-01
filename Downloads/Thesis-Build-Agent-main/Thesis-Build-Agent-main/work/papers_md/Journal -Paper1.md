INDERSCIENCEPUBLISHERS Linking academia, business and industry through research 

Communication Networks and Distributed Systems W 

**International Journal of Communication Networks and Distributed Systems** 

ISSN online: 1754-3924 - ISSN print: 1754-3916 <u>[https://www.inderscience.com/ijcnds](https://www.inderscience.com/jhome.php?jcode=ijcnds)</u> 

## **Effect of user mobility under Rician fading on power allocation for non-orthogonal multiple access strategy** 

Sandeep Singh Rana, Gaurav Verma, O.P. Sahu 

**DOI:** <u>[10.1504/IJCNDS.2024.10053703](https://dx.doi.org/10.1504/IJCNDS.2024.10053703)</u> 

#### **Article History:** 

Received: 09 February 2022 Last revised: 08 December 2022 Accepted: 11 December 2022 Published online: 30 November 2023 

_Copyright © 2024 Inderscience Enterprises Ltd._ 

_Int. J. Communication Networks and Distributed Systems, Vol. 30, No. 1, 2024_ 

70 

# **Effect of user mobility under Rician fading on power allocation for non-orthogonal multiple access strategy** 

# Sandeep Singh Rana*, Gaurav Verma and O.P. Sahu 

Department of Electronics and Communication, NIT – Kurukshetra, Haryana, 136119, India Email: sandeep_61900114@nitkkr.ac.in Email: gaurav@nitkkr.ac.in Email: ops_nitk@yahoomail.co.in *Corresponding author 

**Abstract:** Non-orthogonal multiple access (NOMA) has been envisaged as a promising technique to meet the demand for massive machine-type communication (mMTC) devices. However, designing a NOMA system required a proper comprehensive study of user mobility, user switching, and imperfect successive interference cancellation (Im-SIC). In this paper, the effect of user mobility and Rician fading channel on power allocation for non-orthogonal multiple access (PA-NOMA) strategy is thoroughly investigated. This paper also discusses the challenges faced during the power allocation to multiple NOMA users. Mobility of the users violates the basic channel gain conditions of the NOMA users, therefore, to maintain the fairness index of the individual cell edge users, dynamic power allocation strategy is adopted. Simulation results show that user mobility and Im-SIC have a significant effect on the PA-NOMA strategy for multiple users in terms of sum-rate capacity, average bit error rate, and fairness index. 

**Keywords:** fairness index; PA-NOMA; imperfect SIC; Rician fading; user mobility; user switching. 

**Reference** to this paper should be made as follows: Rana, S.S., Verma, G. and Sahu, O.P. (2024) ‘Effect of user mobility under Rician fading on power allocation for non-orthogonal multiple access strategy’, _Int. J. Communication Networks and Distributed Systems_ , Vol. 30, No. 1, pp.70–84. 

**Biographical notes:** Sandeep Singh Rana is a PhD research scholar in Department of Electronics and Communication Engineering, National Institute of Technology Kurukshetra, India. He received his Bachelor of Technology (BTech) in 2013 from Vaish College of Engineering, Rohtak and Master of Technology (MTech) in 2017 from Deen Bandhu Chhoturam University of Science and Technology, Murthal, Haryana. He has also worked as a Junior Research Fellow in Indira Gandhi Center of Atomic Research, Kalpakkam, Tamilnadu. His area of interests is wireless communication, wireless sensor network, 5G and digital communication, etc. 

Gaurav Verma is working as an Assistant Professor in the Department of Electronics and Communication (ECE) Engineering, National Institute of Technology Kurukshetra, India. He received his MTech in Communication 

Copyright © 2024 Inderscience Enterprises Ltd. 

_Effect of user mobility under Rician fading on PA-NOMA strategy_ 

71 

Systems from National Institute of Technology, Tiruchirappalli (NITT) in 2012, and BTech in ECE Engineering from National Institute of Technology Raipur (NITRR) in 2010. He has completed his PhD degree from National Institute of Technology Kurukshetra. He has more than 35 research papers in various reputed international/national journals. His research interests include cognitive radio, wireless networking, wireless communications and next generation of communication systems. 

O.P. Sahu is presently working as a Professor in the Department of Electronics and Communication Engineering, National Institute of Technology Kurukshetra, India. He received his Bachelor of Engineering (BE) degree in 1989 from Government Engineering College (GEC) Jabalpur, and Master of Technology (MTech) and PhD degree from Kurukshetra University Kurukshetra (KUK), in 1999 and 2005, respectively. He has published more than 60 research papers in the refereed journals and more than 20 articles in international/national conferences. His research interests include signals and systems, digital signal processing, cognitive radio and digital communications, etc. 

### **1 Introduction** 

With the tremendous increase in internet of things (IoTs) devices, it has been a tremendous challenge for telecommunication industry to meet the increasing demand of high availability as well as high spectrum utilisation (Lin et al., 2020; Dai et al., 2015; Liu et al., 2021; Dai et al., 2018). Conventionally (Akbar et al., 2021; Tao et al., 2015; Ghafoor et al., 2022) various orthogonal multiple access techniques have been successfully implemented to the existing wireless network. In orthogonal multiple access, data transmission from the multiple users is achieved by assigning subsets of time-frequency resources to different users. But these are insufficient to address the increasing demand for high data rates and high spectral efficiency out of the limited availability of radio spectrum (Verma and Sahu, 2018; Shi et al., 2020; Kumar and Kumar, 2020). To overcome these issues, non-orthogonal multiple access (NOMA) is a prominent technique to achieve high throughput and supporting a large number of users (Sreya et al., 2021; Tsai and Wei, 2018). The basic idea of NOMA is to serve multiple users over the same radio frequency resource block (Lee and Cho, 2018). The various NOMA techniques have been proposed on how to realise NOMA such as power-domain NOMA, interleave division multiple access (IDMA), or sparse code multiple access (SCMA) (Akbar et al., 2021; Keating et al., 2018). In power-domain NOMA, users are allocated different power levels according to their channel characteristics and location w.r.t. the base station (BS) (Ismail et al., 2020). In IDMA (Kucur et al., 2018), multiple users are assigned different interleaving pattern in the transmit sequence and receiver use this pattern to decode. In SCMA, each user information is conveyed using a unique spreading code according to the spreading matrix (Wu et al., 2018; Liu and Yang, 2021; Deka et al., 2021). With the evolution of 5G techniques, NOMA is adopted to increase the spectral efficiency and maximising the sum-rate capacity of the system. NOMA can be adaptively configured to satisfy the diverse services and applications which make it suitable to be used for future 5G networks and beyond (Kader et al., 2017; Wang et al., 2016). The general framework for the different NOMA schemes, application 

72 _S.S. Rana et al._ 

requirements, prototype, and future research directions are specified in 3rd generation partnership project (3GPP) standard (Ghafoor et al., 2022; Makki et al., 2019). Wan et al. (2019) have proposed a novel NOMA operation unit to accommodate an arbitrary number of users by integrating NOMA with orthogonal resource allocation strategy. They have also incorporated the index modulation technique to improve the data services for edge users. The authors have proposed a unified model for the comprehensive literature survey on implementation aspects and related open issues of NOMA system (Kucur et al., 2018). They have also included multiple-input multiple-output (MIMO) and cooperative communication scenarios for the detailed analysis. A low complexity suboptimal power allocation technique was proposed to maximise the ergodic capacity of MIMO-NOMA system (Sun et al., 2015). Ahmed et al. (2020) considered the multi-user over Rayleigh fading channel and successive interference cancellation (SIC) to analyse the performance of NOMA system. At each terminal, probability density function of signal to interference plus noise ratio (SNIR) is exploited to obtain the outage probability bit error rate. A stochastic geometry approach is proposed to analyse the outage probability and achievable data rates for the downlink and uplink NOMA system in a dense wireless network (Zhang et al., 2017). Kara and Kaya (2018) derived an exact closed-form bit error rate expression under Rayleigh fading channel and SIC process for the downlink system. The derived expressions are validated through simulation to analyse the effect of power allocation on downlink (DL)-NOMA. The impact of BS transmit power level and power control strategies of the user on the D2D connection for two user NOMA system is investigated in Madani and Sodagari (2018). The optimised power allocation coefficients are determined for different modulation schemes for near and far users to analyse the performance of DL-NOMA system in presence of SIC error over the Rayleigh fading channel (Jain et al., 2020; Niharika, 2018). The issues of decoding order mismatch with the user index in cancellation sequence of NOMA with imperfect SIC is addressed in Manglayev et al. (2017a). Ding et al. (2014) investigated the ergodic sum rate and outage performance of NOMA in a downlink scenario with random deployment of users. They found that when the user’s rate and power coefficients are carefully chosen, NOMA users can achieve better outage performance compare to the conventional orthogonal multiple access techniques. Azam et al. (2020) proposed an optimised power role switching non-orthogonal multiple access (OPRS-NOMA) for mobile users under a random waypoint mobility model. Based on channel gain conditions, role of near cell users and far cell users are interchanged. Furthermore, a bisection power optimisation technique is applied to maximise the average sum-rate capacity. Some of the main drawbacks if the user mobility is not taken into consideration while designing the NOMA communication systems especially for the downlink scenario is presented (Masaracchia et al., 2020). Narottama and Shin (2019) proposed a dynamic power allocation (DPA) strategy to maximise the sum-rate capacity of the overall system. In doing so, authors have considered the perfect SIC constraints and while ignoring the issues of multiple users switching. In case of mobile environment, suitability of DPA is more than FPA for PD-NOMA system is highlighted in Mounir et al. (2022). However, to the best of our knowledge, most of the work in power allocation ignores the Im-SIC, user mobility, and user switching conditions for the practical applications of PD-NOMA. Although, having increased in the complexity of the system, yet the real-time parameters need to be considered for the practical scenario. In this paper, the DPA and fixed power allocation (FPA) strategies are considered to discuss the effect of user mobility under Rician fading 

_Effect of user mobility under Rician fading on PA-NOMA strategy_ 

73 

channel on the sum-rate capacity, bit error rate, and fairness index of the system. The key contributions of this paper can be summarised as: 

- Constraints such as Im-SIC, transmit power coefficient, fairness index, etc. are presented for DPA-NOMA and FPA-NOMA systems. 

- Simulation of DPA-NOMA and FPA-NOMA under user mobility and user switching is performed to analyse the performance in terms of sum-rate capacity, fairness index, and bit error rate. 

The rest of the paper is organised as follows: Section 2 defines the system model and problem formulation. Section 3 derives the simulation results for DPA-NOMA and FPA-NOMA strategy under perfect and Im-SIC constraints. Section 4 provides the conclusions of the paper. 

### **2 System model and problem formulation** 

Let us consider a downlink system in which BS transmitted a superposition signal to all the _N_ NOMA users (Dai et al., 2015; Lee and Jung, 2020). Each users decode its own signal considering signal of other lower power coefficient users as interference or noise using SIC process. However, user with the highest power coefficient will decode it signal directly without performing SIC process. The superposition signals of _N_ NOMA users transmitted from the BS can be written as: 



<!-- Start of picture text -->
N<br>x =  i =1 xi ∗ α i ∗ Pt (1)<br><!-- End of picture text -->

where _xi_ is the information of _i_<sup>th</sup> user, _Pt_ is the total transmitted power of the BS and α _i_ is the power allocation coefficient to _i_<sup>th</sup> user. The received signal at the _k_<sup>th</sup> users can be expressed as: 



<!-- Start of picture text -->
N<br>yk = hk ∗  i =1 xi ( t ) ∗ α i ∗ Pt + No (2)<br><!-- End of picture text -->

Without the loss of generality, channel gains are assumed to be ordered as | _h_ 1|<sup>2</sup> ≤ | _h_ 2|<sup>2</sup> ≤ … ≤ | _hN_ |<sup>2</sup> where _hk_ is channel coefficient of the _k_<sup>th</sup> user and _No_ is the additive white gaussian noise (AWGN) power (Thapliyal et al., 2022). Channel gain conditions are considered as an independent and identical distribution Rician fading with mean _μ_ and variance _σ_<sup>2</sup> , which simplifies to Rayleigh fading when _μ_ = 0. At each user, the SIC process is used to decode the instantaneous signal to interference and noise ratio (SINR). For _k_<sup>th</sup> user, where _k_ ϵ [1, _N_ ], the SINR can be expressed as follows: 



<!-- Start of picture text -->
 α k hk 2 <br>Rk = log2  1+ N α i hi 2 + No  (3)<br>  i = k +1 <br><!-- End of picture text -->

Then the SINR of 1st user can be expressed as: 



<!-- Start of picture text -->
 α1 h 1 2 <br>R 1 = log2  1+ N α i hi 2 + No  (4)<br>  i =2 <br><!-- End of picture text -->

74 _S.S. Rana et al._ 

However, this is the case when there is perfect SIC. In case of Im-SIC, there will be residue of previously decoded users, i.e., from 1 to _k_ users which caused interference leads to the problem of SIC errors. Considering the residues of previously decoded users due to SIC errors, the SINR for _k_<sup>th</sup> user can be expressed as follows: 



<!-- Start of picture text -->
 α k hk 2 <br>Rk = log2  1+ N 2 k −1 2  (5)<br> α i hi + ε ∗α i hi + No <br>  i = k +1  i =1 <br><!-- End of picture text -->

where _ɛ_ is the fraction of residue of previously decoded users left due to Im-SIC error assuming that decoding order will remain the same. When _ɛ_ is zero, it means there is no residue of previously decoded users, i.e., signal is perfectly decoded or in simple words, when SIC is perfect. 

### _2.1 Problem formulation_ 

An overall goal of the problem is to maximise the sum-rate capacity under user mobility. For doing so, the power allocation coefficient should be carefully chosen as well as satisfy the minimum transmission rate for the far/edge user. Mathematically, it can be expressed as: 



<!-- Start of picture text -->
N<br>Max (  i =1 RN ) (6)<br><!-- End of picture text -->

w.r.t. α1 + α2 + α3 +  + α _N_ = 1 (6.1) 



<!-- Start of picture text -->
α1 ≥ α2 ≥ α3 ≥  ≥ α N (6.2)<br><!-- End of picture text -->



<!-- Start of picture text -->
N −1<br>α N > ((2 R −1)  i =1 α i ) (6.3)<br><!-- End of picture text -->

here _R_ is the minimum transmission rate for the far/edge user. α _k_ is the power allocation coefficient for _k_<sup>th</sup> users such that sum of power allocation coefficient is equal to one. For simplicity, power allocation coefficients are arranged in decreasing order according to the constraint (6.2). Constraint (6.3) maintains the fairness among the users. Fairness index helps us to determine how fair the system capacity is distributed among the adjacent users is calculated using the equation given below (Manglayev et al., 2017b; Salehi et al., 2020): 



<!-- Start of picture text -->
2<br>N<br>Ri<br>F min = (  i =1 N ) (7)<br>N ∗(  i =1 Ri 2 )<br><!-- End of picture text -->

Fairness index can be ensured by controlling the power allocation among the adjacent users. Initially (Ding et al., 2014; Althunibat et al., 2019) users are distributed randomly around the BS within the cell radius ( _D_ ). The initial position of a user equipment ( _UEn_ ) at time instant _t_ = 0 is taken as [ _XUE_ , _N_ ,0, _YUE_ , _N_ ,0] with BS at [0, 0]. The next positions or coordinates of the _UEn_ are calculated using the previous position with the help of the expression given below: 

_Effect of user mobility under Rician fading on PA-NOMA strategy_ 

75 



<!-- Start of picture text -->
XUE , N , t +1 = XUE , N , t + dBS − UE , N , t , t +1 ∗ cos ( θN , t , t +1 ) (8)<br>YUE , N , t +1 = YUE , N , t + d BS − UE , N , t , t +1 ∗ sin ( θN , t , t +1 ) (9)<br><!-- End of picture text -->

where ( _XUE_ , _N_ , _t_ , _YUE_ , _N_ , _t_ ) donates the previous position of the user _n_ at time _t_ and _dUE_ , _N_ , _t_ , _t_ +1 is the Euclidean distance between new position at time instant _t_ + 1 and previous position at time instant _t_ (Narottama and Shin, 2019). Euclidean distance method is used to determine the distance between the present and previous position of the user. Algorithm 1 shows the user mobility strategies followed to perform the simulation. 

**Algorithm 1** User mobility strategy 

**Input:** Consider the _N_ users. Initial position of _UEn_ is ( _XUE_ , _N_ ,0, _YUE_ , _N_ ,0) at time instant _t_ . Uniform speed: [ _Sn_ _min, _Sn__ max] Direction angle: [ _θn__ min, _θn__ max] Distance between _BS_ and _UEN_ at time instant ( _t_ ) is calculated using Euclidean distance formula: 



<!-- Start of picture text -->
d BS − UE , N , t = ( X BS − XUE , N , t )2 + ( YBS − YUE , N , t )2<br><!-- End of picture text -->

Next coordinates of the _UEN_ at time instant ( _t_ + 1) is computed _dUE_ , _N_ , _t_ +1 using equations (8) and (9). 

The channel gain characteristic varies with the change in positions of the users w.r.t. BS (Aalo et al., 2016; Yin et al., 2019). User position plays an important role in attaining the good channel conditions. So, it is necessary to have the information of current channel gain conditions of the user w.r.t. the user position. In addition to this, to fulfil the requirements of NOMA system, we allocate more power to far users and less power to near users (i.e., users with the worst channel gain coefficients shall get the higher power fraction) (Yang et al., 2017; Mouni et al., 2021). For the conventional FPA-NOMA system, power allocation coefficients are fixed throughout the simulation. Whereas in DPA-NOMA system, selections of power allocation coefficient are dynamic and satisfy the constraints of equation (6). While allocating transmitting power to the users, the change in position of the near and far user (i.e., user switching condition) is also taken into consideration. User switching condition means that the near user became the far user and the far user became the near user. Algorithm 2 defines the procedure for computing the sum-rate capacity, bit error rate, and fairness index for FPA-NOMA and DPA-NOMA respectively. 

**Algorithm 2** Procedure for computing the fixed and dynamic power allocated coefficient, 

sum-rate capacity, bit error rate and fairness index 

**Input:** Random generation of next positions of the individual users _UE_ 1, _UE_ 2, …, _UEN_ and calculate the distance between _BS_ and _UEN_ ( _dBS_ – _UE_ , _N_ , _t_ ). The total simulated user positions derived from equations (8) and (9) are denoted by the time instant ( _tm_ = 26 where _m_ = 1, 2, 3, …, 26). 

**Initialisation:** For simplicity, assuming only 2 users. Transmitted power ( _Pt_ = 0:2:50 dBm). For FPA-NOMA, power allocation coefficients are fixed (i.e., 0.75 and 0.25). 

For DPA-NOMA, compute the dynamic power allocation coefficient (DPA) for ( _tm_ ) time instants user locations. 

Calculate _dBS_ – _UE_ , _N_ , _t_ for each user 

**If** _dBS_ – _UE_ ,1, _t_ > _dBS_ – _UE_ ,2, _t_ **then** 

76 _S.S. Rana et al._ 

More power allocated coefficient (i.e., α1 > α2) will be allocated to 1st user 

**Else if** _dBS_ – _UE_ ,1, _t_ < _dBS_ – _UE_ ,2, _t_ **then** 

More power allocated coefficient (i.e., α2 > α1) will be allocated to 2nd user 

#### **End if** 

Calculate capacity for 1st user and 2nd user. 

**For** Transmitted power ( _Pt_ = 46 dBm). 

**For** _t_ in user ( _t_ = 1) positions 

**For** _N_ in user equipment ( _UEN_ = 2) 

Compare the average individual sum-rate capacity, average bit error rate and fairness index for analyse the impact of Im-SIC on the system. 

**End for End for End for End for End for** 

### **3 Simulation results** 

For simplicity, it is considered that the users _UE_ 1 and _UE_ 2 are moving with uniform speed and in any direction w.r.t. BS within the cell radius of 100 m. Unless other stated, the simulation parameters are defined in Table 1. 

**Table 1** Simulation parameters 

|_Parameter_|_Value_|
|---|---|
|Bandwidth|20 MHz|
|Carrier frequency|1 GHz|
|Channel model|Rician fading|
|Cell radius|100 m|
|Path loss exponent|4|
|Noise power spectral density (_No_)|–174 dBm/Hz|
|Transmit power (_Pt_)|0:2:50 dBm|
|Message length (packets)|1e5|
|Epsilon (_ɛ_)|10<sup>–4</sup>|



For conventional FPA-NOMA system, we have taken fixed power allocation coefficient as [0.75 0.25]. However, in case of DPA-NOMA system, DPA coefficients are selected dynamically such that they will satisfy equations (6.1), (6.2) and (6.3) constraints of equation (6). The computed DPA-NOMA power allocation coefficients are given below: 



<!-- Start of picture text -->
 PA 1   0.0204 0.6770  0.0403 <br>=<br>    (10)<br> PA 2  2×26  0.9796 0.3230  0.9597 <br><!-- End of picture text -->

_Effect of user mobility under Rician fading on PA-NOMA strategy_ 

77 

The overall system capacity or throughput for the range of transmit power (0:2:50 dBm) and different simulated user positions denoted by time instants ( _tm_ , where _m_ = 1, 2, 3, …, 26) are inspected to analyse the impact of FPA-NOMA and DPA-NOMA under perfect and Im-SIC constraint as shown in Figure 1. For both FPA-NOMA and DPA-NOMA system, the overall throughput is achieved at user position ( _t_ 19) having user-1 coordinates (–44.6752, 77.0747) and user-2 coordinates (32.6551, –68.8018) respectively. With the increase in transmit power, the overall system throughput increased for both FPA-NOMA and DPA-NOMA. For perfect SIC, the highest throughput achieved is nearly same as 250 Mbps for FPA-NOMA and DPA-NOMA whereas for Im-SIC, the highest throughput achieved is 68.831 Mbps and 71.426 Mbps for FPA-NOMA and DPA-NOMA respectively. The user locations w.r.t. to BS derived by equations (8) and (9) are given below: 



<!-- Start of picture text -->
 d BS − UE ,1, t   66.0299 74.1392  73.7705 <br>=<br>    (11)<br> dBS − UE ,2, t  2×26  16.1016 65.9790  28.6522 <br><!-- End of picture text -->

**Figure 1** Shows the overall throughput v/s the transmit power and no. of simulated positions with perfect or Im-SIC constraint (see online version for colours) 



<!-- Start of picture text -->
Subplot 1: FPA Subplot 2: FPA with SIC<br>72<br>240<br>69 71<br>250<br>70<br>220<br>68.5 69<br>200<br>200 68<br>68 67<br>150 50 180<br>Throughput in (MBps) 20 50 66<br>Throughput in (MBps)<br>20 10 160 10 65<br>Transmit power(dBm) 0 0 Transmit power(dBm)<br>No. of simulated positions(tm) No. of simulated positions(tm)<br>Subplot 3: DPA Subplot 4: DPA with SIC<br>72<br>240<br>250 72 71<br>70<br>220 70<br>200 69<br>200 68 68<br>150 66 67<br>180<br>Thoout nps) 20 50 Throughput in (MBps) 20 50 66<br>10 160 10 65<br>0 0 Transmit power(dBm) 0 0 Transmit power(dBm)<br>No. of simulated positions(tm) No. of simulated positions(tm)<br><!-- End of picture text -->

During the entire simulation, there are 12 times user switching takes place. Figure 2 shows the variation of user distance w.r.t. BS v/s the no. of simulated positions. For user-1 and user-2, multiple times users are switched between the near user and far user. Due to these users switching, there is frequent variation in power allocation coefficient 

78 _S.S. Rana et al._ 

among the users which impacts the individual performance of the user. In addition to this, the impact of Im-SIC is on the near user as it performs a decoding process for its data. Even for a small _ɛ_ value, i.e., 10<sup>–4</sup> of error propagation, there is a significant impact on the average sum-rate capacity of the users. Figure 3 shows the overall throughput of FPA-NOMA and DPA-NOMA with and/or without Im-SIC constraint for user-1 and user-2 respectively. 

**Figure 2** Shows the variation of user distance w.r.t. BS v/s no. of simulated positions ( _tm_ ) (see online version for colours) 



<!-- Start of picture text -->
100<br>06<br>80<br>70<br>60<br>50<br>40 ø<br>User distance from the BS<br>30<br>20 User Switching e<br>10 U ser-1 positions<br>User -2 positions<br>5 10 15 20 25<br>No. of simulated positions(tm)<br>Shows the overall throughput of FPA-NOMA and DPA-NOMA with and/or without<br>Im-SIC constraint for user-1 and user-2 respectively (see online version for colours)<br>200<br>FP A<br>e - FP A with SIC<br>150 D PA<br> DPA  with SIC<br>100<br>Throughput in (MBps)<br>50<br>5 10 15 20 25<br>No. of simulated positions(tm)<br><!-- End of picture text -->

**Figure 3** Shows the overall throughput of FPA-NOMA and DPA-NOMA with and/or without Im-SIC constraint for user-1 and user-2 respectively (see online version for colours) 

_Effect of user mobility under Rician fading on PA-NOMA strategy_ 

79 

**Figure 4** Shows the variation of fairness index v/s number of user positions (see online version for colours) 



<!-- Start of picture text -->
1 6 ö<br>0.9<br>11<br>0.8<br>Q<br>0.7<br>0.6<br>0.5<br>Fairne s  Index<br>0.4<br>0.3<br>0.2 -F I-FPA<br>F I-FPA with SIC<br>0.1 F I-DPA<br>— F I-DPA with SIC<br>0<br>5 10 15 20 25<br>No. of simulated positions(tm)<br>Shows the variation of average bit error rate v/s number of user position<br>(see online version for colours)<br>1<br>0.9 • FPA user-1<br>DPA user-1<br>0.8 F PA user-2<br>D PA user-2<br>0.7<br>0.6<br>0.5 φ<br>0.4<br>Ind i vdual bit e r o r  ate (BER)<br>0.3<br>5 10 15 20 25<br>No. of simulated positions(tm)<br><!-- End of picture text -->

**Figure 5** Shows the variation of average bit error rate v/s number of user position (see online version for colours) 

For both FPA-NOMA and DPA-NOMA system, the overall throughput is achieved at user position ( _t_ 19), i.e., user-1 coordinates (–44.6752, 77.0747) and user-2 coordinates (32.6551, –68.8018) respectively at transmit power of 46 dBm. For perfect SIC, the overall throughput is nearly same for FPA-NOMA and DPA-NOMA (i.e., 243.46 Mbps). However, for Im-SIC, the overall throughput is 68.831 Mbps and 71.426 Mbps for FPA-NOMA and DPA-NOMA respectively. Figure 4 shows the variation of fairness index v/s no. of user positions for FPA-NOMA and DPA-NOMA. Due to the proper 

80 _S.S. Rana et al._ 

selection of power allocation coefficient, the fairness index of DPA-NOMA is higher in most of user positions. In terms of fairness index, DPA-NOMA shows an improvement of 2.60% as compared to FPA-NOMA. It is also noted that fairness index for Im-SIC constraints perform better than perfect SIC constraint. This is due to the fair power allocation between users even though overall system throughput is less for Im-SIC constraint. For Im-SIC, fairness index shows an improvement of 22.63% and 29.37% for FPA-NOMA and DPA-NOMA respectively. Figure 5 shows the variation of bit error rate for FPA-NOMA and DPA-NOMA at user positions. For perfect SIC, bit error rate is nearly same for both user-1 and user-2 however for Im-SIC, bit error rate fluctuates when the users rapidly switches/exchange its positions. Figures 6 and 7 show the variations of throughput v/s the number of user positions. For user-1, there is no impact of Im-SIC on throughput of FPA-NOMA and DPA-NOMA. However, there is significant impact of user switching on the performance of DPA-NOMA. For user-1, DPA-NOMA with or without Im-SIC achieved the highest throughput of 59.049 Mbps at user position ( _t_ 12) with coordinates (63.1433, –17.1137) whereas for FPA-NOMA with or without Im-SIC, the highest throughput achieved is 20.1114 Mbps at user positions ( _t_ 3) with coordinates (–54.4113, 35.2575). For user-2, there is significant impact of Im-SIC on the NOMA system. For perfect SIC, the highest throughput achieved is 466.82 Mbps and 476.15 Mbps for FPA-NOMA and DPA-NOMA at user position ( _t_ 19) with coordinates (32.6551, –68.8018). However, for Im-SIC, the highest throughput achieved is 117.60 Mbps at user position ( _t_ 26) with coordinates (22.5745, –17.6448) and 132.54 Mbps at user position ( _t_ 9) with coordinates (70.1470, 4.6652) for FPA-NOMA and DPA-NOMA respectively. 

**Figure 6** Shows the individual throughput (Mbps) v/s no. of user positions (user-1) (see online version for colours) 

















_Effect of user mobility under Rician fading on PA-NOMA strategy_ 

81 

- **Figure 7** Shows the individual throughput (Mbps) v/s no. of user positions (user-2) (see online version for colours) 

















### **4 Conclusions** 

In this paper, the effects of user mobility and Im-SIC on the power allocation strategy for NOMA have been investigated by using three metrics, sum-rate capacity, fairness index, and bit error rate. In terms of the performance, the average system throughput is nearly the same for FPA-NOMA and DPA-NOMA with or without Im-SIC constraints. However, there is a significant reduced in system throughput of Im-SIC system as compare to perfect SIC system. In terms of fairness index, DPA-NOMA have better fairness index than FPA-NOMA in most of the user positions whereas in terms of bit error rate, DPA-NOMA shows fluctuation due to the users switching as compare to FPA-NOMA. The performance of the NOMA system depends on the various parameters such as perfect or Im-perfect channel conditions, user mobility and user switching which cannot be ignored while selecting power allocation strategy. The effect of user clustering or user pairing problems and SIC ordering challenges on the performance metrics parameters will be explored in our future research work. 

### **References** 

> Aalo, V.A., Mukasa, C. and Efthymoglou, G.P. (2016) ‘Effect of mobility on the outage and BER performances of digital transmissions over Nakagami-m fading channels’, _IEEE Trans. Veh. Technol._ , Vol. 65, No. 4, pp.2715–2721, DOI: 10.1109/TVT.2015.2421502. 

> Ahmed, M.A., Baz, A. and Tsimenidis, C.C. (2020) ‘Performance analysis of NOMA systems over Rayleigh fading channels with successive interference cancellation’, _IET Commun._ , Vol. 14, No. 6, pp.1065–1072, DOI: 10.1049/iet-com.2019.0504. 

> Akbar, A., Jangsher, S. and Bhatti, F.A. (2021) ‘NOMA and 5G emerging technologies: a survey on issues and solution techniques’, _Computer Networks_ , 8 May, Vol. 190, Elsevier B.V., DOI: 10.1016/j.comnet.2021.107950. 

82 _S.S. Rana et al._ 

- Althunibat, S., Badarneh, O.S. and Mesleh, R. (2019) ‘Random waypoint mobility model in space modulation systems’, _IEEE Commun. Lett._ , Vol. 23, No. 5, pp.884–887, DOI: 10.1109/ LCOMM.2019.2907947. 

- Azam, I., Shahab, M.B. and Shin, S.Y. (2020) ‘Role switching and power allocation technique for mobile users in non-orthogonal multiple access’, _Phys. Commun._ , Vol. 43, p.101179, DOI: 10.1016/j.phycom.2020.101179. 

- Dai, L., Wang, B., Ding, Z., Wang, Z., Chen, S. and Hanzo, L. (2018) ‘A survey of non-orthogonal multiple access for 5G’, _IEEE Commun. Surv. Tutorials_ , Vol. 20, No. 3, pp.2294–2323, DOI: 10.1109/COMST.2018.2835558. 

- Dai, L., Wang, B., Yuan, Y., Han, C.L.I.S. and Wang, Z. (2015) ‘Non-orthogonal multiple access for 5G: solutions, challenges, opportunities, and future research trends’, _IEEE Commun. Mag._ , Vol. 53, No. 9, pp.74–81, DOI: 10.1109/MCOM.2015.7263349. 

- Deka, K., Thomas, A. and Sharma, S. (2021) ‘OTFS-SCMA: a code-domain NOMA approach for orthogonal time frequency space modulation’, _IEEE Trans. Commun._ , Vol. 69, No. 8, pp.5043–5058, DOI: 10.1109/TCOMM.2021.3075237. 

- Ding, Z., Yang, Z., Fan, P. and Poor, H.V. (2014) ‘On the performance of non-orthogonal multiple access in 5G systems with randomly deployed users’, _IEEE Signal Process. Lett._ , Vol. 21, No. 12, pp.1501–1505, DOI: 10.1109/LSP.2014.2343971. 

- Ghafoor, U., Ali, M., Khan, H.Z., Siddiqui, A.M. and Naeem, M. (2022) ‘NOMA and future 5G & B5G wireless networks: a paradigm’, _J. Netw. Comput. Appl._ , Vol. 204, p.103413 [online] https://doi.org/10.1016/j.jnca.2022.103413. 

- Ismail, S., D’Andreagiovanni, F., Lakhlef, H. and Imine, Y. (2020) ‘Recent advances on 5G resource allocation problem using PD-NOMA’, _2020 Int. Symp. Networks, Comput. Commun. ISNCC 2020_ , DOI: 10.1109/ISNCC49221.2020.9297208. 

- Jain, M., Soni, S., Sharma, N. and Rawal, D. (2020) ‘Performance analysis at far and near user in NOMA based system in presence of SIC error’, _AEU – Int. J. Electron. Commun._ , Vol. 114, p.152993, DOI: 10.1016/j.aeue.2019.152993. 

- Kader, M.F., Shahab, M.B. and Shin, S.Y. (2017) ‘Exploiting non-orthogonal multiple access in cooperative relay sharing’, _IEEE Commun. Lett._ , Vol. 21, No. 5, pp.1159–1162, DOI: 10.1109/LCOMM.2017.2653777. 

- Kara, F. and Kaya, H. (2018) ‘BER performances of downlink and uplink NOMA in the presence of SIC errors over fading channels’, _IET Commun._ , Vol. 12, No. 15, pp.1834–1844, DOI: 10.1049/iet-com.2018.5278. 

- Keating, R., Ratasuk, R. and Ghosh, A. (2018) ‘Investigation of non-orthogonal multiple access techniques for future cellular networks’, _IEEE Veh. Technol. Conf._ , September, Vol. 2017, pp.1–5, DOI: 10.1109/VTCFall.2017.8288405. 

- Kucur, O., Karabulut Kurt, G., Shakir, M.Z. and Ansari, I.S. (2018) ‘A tutorial on nonorthogonal multiple access for 5G and beyond’, _Wirel. Commun. Mob. Comput._ , DOI: 10.1155/2018/ 1907506. 

- Kumar, A. and Kumar, K. (2020) ‘Multiple access schemes for cognitive radio networks: a survey’, _Phys. Commun._ , Vol. 38, p.100953, DOI: 10.1016/j.phycom.2019.100953. 

- Lee, G. and Cho, D.H. (2018) ‘Performance improvement of NOMA scheme based on gain of narrow and wide beams’, _IEEE Trans. Veh. Technol._ , Vol. 67, No. 8, pp.7821–7825, DOI: 10.1109/TVT.2018.2835668. 

- Lee, I.H. and Jung, H. (2020) ‘User selection and power allocation for downlink NOMA systems with quality-based feedback in Rayleigh fading channels’, _IEEE Wirel. Commun. Lett._ , Vol. 9, No. 11, pp.1924–1927, DOI: 10.1109/LWC.2020.3008174. 

- Lin, B., Tang, X. and Ghassemlooy, Z. (2020) ‘A power domain sparse code multiple access scheme for visible light communications’, _IEEE Wirel. Commun. Lett._ , Vol. 9, No. 1, pp.61–64, DOI: 10.1109/LWC.2019.2941853. 

_Effect of user mobility under Rician fading on PA-NOMA strategy_ 

83 

- Liu, L., Sun, B., Wu, Y. and Tsang, D.H.K. (2021) ‘Latency optimization for computation offloading with hybrid NOMA-OMA transmission’, _IEEE Internet Things J._ , Vol. 8, No. 8, pp.6677–6691, DOI: 10.1109/JIOT.2021.3055510. 

- Liu, Z. and Yang, L.L. (2021) ‘Sparse or dense: a comparative study of code-domain NOMA systems’, _IEEE Trans. Wirel. Commun._ , Vol. 20, No. 8, pp.4768–4780, DOI: 10.1109/TWC. 2021.3062235. 

- Madani, N. and Sodagari, S. (2018) ‘Performance analysis of non-orthogonal multiple access with underlaid device-to-device communications’, _IEEE Access_ , Vol. 6, No. C, pp.39820–39826, DOI: 10.1109/ACCESS.2018.2855753. 

- Makki, B., Chitti, K., Behravan, A. and Alouini, M.S. (2019) ‘A survey of NOMA: current status and open research challenges’, _IEEE Open J. Commun. Soc._ , December, Vol. 1, pp.179–189, DOI: 10.1109/OJCOMS.2020.2969899. 

- Manglayev, T., Kizilirmak, R.C., Kho, Y.H., Bazhayev, N. and Lebedev, I. (2017a) ‘NOMA with imperfect SIC implementation’, _17th IEEE Int. Conf. Smart Technol. EUROCON 2017 – Conf. Proc._ , July, pp.22–25, DOI: 10.1109/EUROCON.2017.8011071. 

- Manglayev, T., Kizilirmak, R.C. and Kho, Y.H. (2017b) ‘Optimum power allocation for non-orthogonal multiple access (NOMA)’, _Appl. Inf. Commun. Technol. AICT 2016 – Conf. Proc._ , pp.5–8, DOI: 10.1109/ICAICT.2016.7991730. 

- Masaracchia, A., Nguyen, V-L. and Nguyen, M. (2020) ‘The impact of user mobility into non-orthogonal multiple access (NOMA) transmission systems’, _EAI Endorsed Trans. Ind. Networks Intell. Syst._ , Vol. 7, No. 24, p.166669, DOI: 10.4108/eai.21-10-2020.166669. 

- Mouni, N.S., Kumar, A. and Upadhyay, P.K. (2021) ‘Adaptive user pairing for NOMA systems with imperfect SIC’, _IEEE Wirel. Commun. Lett._ , Vol. 10, No. 7, pp.1547–1551, DOI: 10.1109/LWC.2021.3074036. 

- Mounir, M., El_Mashade, M.B. and Aboshosha, A.M. (2022) ‘On the selection of power allocation strategy in power domain non-orthogonal multiple access (PD-NOMA) for 6G and beyond’, _Trans. Emerg. Telecommun. Technol._ , Vol. 33, No. 6, pp.1–24, DOI: 10.1002/ett.4289. 

- Narottama, B. and Shin, S.Y. (2019) ‘Dynamic power allocation for non-orthogonal multiple access with user mobility’, _2019 IEEE 10th Annu. Inf. Technol. Electron. Mob. Commun. Conf. IEMCON 2019_ , No. 1, pp.442–446, DOI: 10.1109/IEMCON.2019.8936269. 

- Niharika, G. (2018) ‘Performance comparison of modulation schemes for downlink NOMA’, _Proc. 2nd Int. Conf. Inven. Syst. Control. ICISC 2018_ , pp.1431–1433, DOI: 10.1109/ICISC.2018. 8399043. 

- Salehi, F., Neda, N. and Majidi, M.H. (2020) ‘Max-min fairness in downlink non-orthogonal multiple access with short packet communications’, _AEU – Int. J. Electron. Commun._ , Vol. 114, p.153028, DOI: 10.1016/j.aeue.2019.153028. 

- Shi, Z., Gao, W., Zhang, S., Liu, J. and Kato, N. (2020) ‘Machine learning-enabled cooperative spectrum sensing for non-orthogonal multiple access’, _IEEE Trans. Wirel. Commun._ , Vol. 19, No. 9, pp.5692–5702, DOI: 10.1109/TWC.2020.2995594. 

- Sreya, G., Saigadha, S., Mankar, P.D., Das, G. and Dhillon, H.S. (2021) ‘Adaptive rate NOMA for cellular IoT networks’, Vol. 2337, No. C, pp.1–5, DOI: 10.1109/lwc.2021.3132932. 

- Sun, Q., Han, S., Chin-Lin, I. and Pan, Z. (2015) ‘On the ergodic capacity of MIMO NOMA systems’, _IEEE Wirel. Commun. Lett._ , Vol. 4, No. 4, pp.405–408, DOI: 10.1109/LWC. 2015.2426709. 

- Tao, Y., Liu, L., Liu, S. and Zhang, Z. (2015) ‘A survey: several technologies of non-orthogonal transmission for 5G’, _China Commun._ , Vol. 12, No. 10, pp.1–15, DOI: 10.1109/CC.2015. 7315054. 

- Thapliyal, S., Pandey, R. and Charan, C. (2022) ‘NOMA-based UAV system under finite blocklength regime with analysis in Rician fading channel’, _Digit. Signal Process. A Rev. J._ , January, Vol. 120, pp.1–15, DOI: 10.1016/j.dsp.2021.103253. 

84 _S.S. Rana et al._ 

- Tsai, Y.R. and Wei, H.A. (2018) ‘Quality-balanced user clustering schemes for non-orthogonal multiple access systems’, _IEEE Commun. Lett._ , Vol. 22, No. 1, pp.113–116, DOI: 10.1109/ LCOMM.2017.2766618. 

- Verma, G. and Sahu, O.P. (2018) ‘Intelligent improvement in throughput of cognitive radio journal’, _Sales Excell._ , Vol. 27, Nos. 1–2, pp.64–65, DOI: 10.1007/s35141-017-0136-7. 

- Wan, D., Wen, M., Cheng, X., Mumtaz, S. and Guizani, M. (2019) ‘A promising non-orthogonal multiple access based networking architecture: motivation, conception, and evolution’, _IEEE Wirel. Commun._ , Vol. 26, No. 5, pp.152–159, DOI: 10.1109/MWC.2019.1900021. 

- Wang, Y., Ren, B., Sun, S., Kang, S. and Yue, X. (2016) ‘Analysis of non-orthogonal multiple access for 5G’, _China Commun._ , Vol. 13, No. 2, pp.52–66, DOI: 10.1109/cc.2016.7405722. 

- Wu, Z., Lu, K., Jiang, C. and Shao, X. (2018) ‘Comprehensive study and comparison on 5G NOMA schemes’, _IEEE Access_ , Vol. 6, No. C, pp.18511–18519, DOI: 10.1109/ACCESS. 2018.2817221. 

- Yang, Z., Ding, Z., Fan, P. and Al-Dhahir, N. (2017) ‘The impact of power allocation on cooperative non-orthogonal multiple access networks with SWIPT’, _IEEE Trans. Wirel. Commun._ , Vol. 16, No. 7, pp.4332–4343, DOI: 10.1109/TWC.2017.2697380. 

- Yin, Y., Peng, Y., Liu, M., Yang, J. and Gui, G. (2019) ‘Dynamic user grouping-based NOMA over Rayleigh fading channels’, _IEEE Access_ , Vol. 7, pp.110964–110971, DOI: 10.1109/ ACCESS.2019.2934111. 

- Zhang, Z., Sun, H. and Hu, R.Q. (2017) ‘Downlink and uplink non-orthogonal multiple access in a dense wireless network’, _IEEE J. Sel. Areas Commun._ , Vol. 35, No. 12, pp.2771–2784, DOI: 10.1109/JSAC.2017.2724646. 

