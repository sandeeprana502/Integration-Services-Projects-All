2023 International Conference on Modeling, Simulation & Intelligent Computing (MoSICom) December, 7-9, 2023, BITS Pilani Dubai Campus, Dubai, UAE 

# A Q-NF Pairing in NOMA-IoT System Under Im-SIC 

|Sandeep Singh Rana|Gaurav Verma|O. P. Sahu|
|---|---|---|
|_Dept. of Electronics and Communication_<br>|_Dept. of Electronics and Communication_|_Dept. of Electronics and Communication_|
|_National Institute of Technology_|_National Institute of Technology_|_National Institute of Technology_|
|Kurukshetra, India -136119|Kurukshetra, India -136119|Kurukshetra, India -136119|
|sandeeprana502@gmail.com|gaurav@nitkkr.ac.in|ops<br>nitk@yahoo.co.in|



**_Abstract_ —In this paper, we have proposed a Quadrature Near-Far (Q-NF) pairing scheme and obtained the lower bound conditions for optimizing the power allocation (PA) coefficients in presence of imperfect successive interference cancellation (ImSIC) for non-orthogonal multiple access (NOMA) based internet of things (IoTs) system. This paper also discusses the challenges faced during the IoT device pairing and power allocation in multiple NOMA users scenario under minimum rate constraints. Simulation results show that our proposed Q-NF pairing scheme and optimum power allocation coefficient strategy outperform the other user pairing and power allocation strategies in terms of total sum-rate capacity, overall-bit error rate (BER), and outage probability.** 

**_Index Terms_ —Im-SIC, PA-NOMA, Q-NF pairing, User Mobility.** 

## I. INTRODUCTION 

With the tremendous increase in internet of things (IoTs) devices, it has been a tremendous challenge for telecommunication industry to achieve higher availability and low Latency in dense network [1]–[5]. The existing practical approaches using conventional orthogonal multiple access (OMA) techniques can not fulfilled the unprecedented growth of wireless network [6]–[8]. In OMA, variation of time-frequency domain amongst the multiple user to achieve the higher data rate. But the existing approaches are insufficient to address the demand of high data bandwidth and low latency by utilizing the limited available radio spectrum. To overcome these limitations, nonorthogonal multiple access (NOMA) technique is one of the promising 5G solutions to achieve the high throughput and support the large number of mobile devices [9], [10]. The basic principle behind NOMA is to accommodate multiple connected devices within the same radio frequency resource block. We can broadly classified the NOMA as: power domain (PD-NOMA) and code-domain (CD-NOMA) [7], [11]. In PDNOMA [12], [13], different power levels are allocated to the multiple users simultaneously based on their user location channel characteristics w.r.t. the connected base station whereas in CD-NOMA [14], [15], pseudo-random sequence number is assigned to the each devices and then transmitted. With the accommodations of enhanced mobile broadband (eMBB), massive machine-type communication (mMTC) and ultra reliable low latency communication (URLLC) features in 5G technology, they have enabled the options of integrating 

services to high-reliability and mission-critical applications and lead to higher data-bandwidth and low latency [16] [17]. Under 3rd generation partnership project (3GPP), the generalized framework of 5G network, application requirements, design prototype, and future research directions are summarized to address the unprecedented growth of data demand [18], [19]. A comprehensive literature survey on implementation aspects of 5G network and other related open issues is discussed in [8], [20]. They have also included multiple-input multipleoutput (MIMO) and cooperative communication scenarios for the detailed analysis. A low complexity sub-optimal power allocation technique was proposed to maximize the ergodic capacity of MIMO-NOMA system [21], [22]. Performance of NOMA system under multi-user over rayleigh fading channel under successive interference cancellation conditions are analyzed by Ahmed et al. in [23]. At each terminal, probability density function of signal to interference plus noise ratio (SINR) is exploited to obtain the outage probability and bit error rate. In [24], authors developed a stochastic geometry approach to analyze the outage probability and achievable data rates for the downlink and uplink NOMA system in a dense wireless network. For 2-user in multicell downlink NOMA system [25], a modified poisson cluster process (PCP) method is proposed to distribute the NOMA user pairs within the multi-cell along with an optimal power allocation strategy to minimize the maximal outage probability of NOMA users and improve the spectral efficiency and throughput of the network. Kara et al. [26] derived an exact closed-form bit error rate expression under rayleigh fading channel and successive interference cancellation (SIC) process for the downlink system. These expressions are graphically analyzed through simulation on downlink NOMA system. The optimum power allocation coefficient are derived to minimize the pair outage probability (POP) for a reliable communication protocol with Imperfect SIC [27]. The impact of base station transmit power level and power control strategies of the user on the D2D connection for two user NOMA system is investigated in [28]. The optimized power allocation coefficients are determined for different modulation schemes for near and far users to analyze the performance of DL-NOMA system in presence of successive interference cancellation error over the rayleigh fading channel [29]. The issues of decoding order 

979-8-3503-9341-5/23/$31.00 ©2023 IEEE 

653 

Authorized licensed use limited to: NATIONAL INSTITUTE OF TECHNOLOGY KURUKSHETRA. Downloaded on December 18,2024 at 09:59:26 UTC from IEEE Xplore.  Restrictions apply. 

mismatch with the user index in cancellation sequence of NOMA with imperfect successive interference cancellation (SIC) is addressed in [30]. Ding et al. [31] demonstrate that NOMA users can achieve better outage performance compared to the OMA under proper choice of user targeted rate and power coefficient. Using random waypoint mobility model, an optimized power role switching non-orthogonal multiple access (OPRS-NOMA) based on channel gain conditions is proposed by authors in [32]. In addition to this, a bisection power optimization technique is also applied. A dynamic power allocation for a perfect SIC model is also utilized to maximize the sum-rate capacity of the overall NOMA system [33]. However, authors have neglected the possibility of multiple users switching due to mobility of the devices around the base station. In most of the literature works, authors have not considered the both conditions of user mobility and role switching simultaneously. Although, having increased in the complexity of the system, yet the real-time parameters need to be considered for the practical scenario. Performance analysis of user effective capacity (EC) and user pairing strategy on the uplink NOMA and OMA network under quality of service (QoS) delay constraints are discussed in [25]. Dynamic power allocation and user pairing strategy helps us to minimize the overall outage probability under minimum rate constraints [34]. In this paper, the optimum power allocation and user pairing within sub-channel are proposed to minimized the overall outage probability and maximized the achievable sumrate capacity under imperfect successive interference cancellation (SIC) conditions. The key contributions of this paper can be summarized as: 

- We have proposed a quadrature near-far user pairing (QNF) scheme for sub channel assignment problem under Im-SIC conditions. 

- A lower bound conditions on the individual users within the sub channel is determined to obtain the optimum power allocation coefficient. 

- We have also derived the relation between the minimum rate constraints and power allocation coefficient to minimize the overall outage probability. 

The rest of the paper is organized as follows: Section II and III defines the system model and problem formulation. Section IV illustrate the simulation results for the user pairing and power allocation problem. Section V discusses the conclusion and future scope of the paper followed with conflict of interest and external funding agency details in subsequent sections VI and VII respectively. 

## II. SYSTEM MODEL AND PROBLEM FORMULATION 

We have considered a downlink NOMA-IoT system comprise of base station and N number of users denoted by n= _{_ 1 _,_ 2 _, ..N }_ . The transmitted signal from the base station can be written as 



<!-- Start of picture text -->
Base<br>User<br>User Pairing Link<br>NOMA Transmission Link<br>Fig. 1. System Model.<br><!-- End of picture text -->

where _xi,j_ = ∑∑ _Ki_ =1 _Nj_ =1<sup>_xi,j_isthesuperpositionsignalof</sup> j users at i sub channel. _h_<sup>_U_</sup> _i,j_<sup>=</sup> _λi,jgi,j_ is channel gain coefficient of j user in i sub-channel, _gi,j_ is the small scale fading coefficient for a rayleigh fading channel and _λi,j_ is large scale fading coefficient which is given by equation 2 as defined in [35]: 



<!-- Start of picture text -->
λo<br>λi,j = ( − 1 χ ) (2)<br>( xBS − xn ) 2 + ( yBS − yn ) 2 +  H 2 2<br><!-- End of picture text -->

where, _λo_ is the channel power gain at 1m, H is the altitude of base station and _χ_ is path loss exponent. Im-SIC conditions means users are not decoded properly and there is error propagation denoted by _ϵ ∈_ [0 _,_ 1] while decoding the user signal successively. Here, 0 means perfect SIC and 1 means imperfect SIC. At k sub-channel, the transmission rate for each user-1 and user-2 can be calculated using the following equations: 



<!-- Start of picture text -->
ak, 1 Ptot|hk, 1 | 2<br>Rk, 1 =  B  log2 1 + (3)<br>ϵak, 2 Ptotx|hk, 1 | 2 +  σ 2<br><!-- End of picture text -->



<!-- Start of picture text -->
ak, 2 Ptot|hk, 2 | 2<br>Rk, 2 =  B  log2 1 + (4)<br>ak, 1 Ptot|hk, 2 | 2 +  σ 2<br><!-- End of picture text -->

In case of OMA, the transmit rate of user-1 and user-2 can be calculated as 



<!-- Start of picture text -->
Rk, OMA 1 = 1 1 + Ptot|hk, 1 | 2 (5)<br>2 B  log2 σ 2<br>Rk, OMA 2 = 1 1 + Ptot|hk, 2 | 2 (6)<br>2 B  log2 σ 2<br><!-- End of picture text -->

III. PROBLEM FORMULATION 

To achieve the higher sum-rate capacity under user mobility and minimized the transmission rate constraints, we have formulated the problem mathematically as described in below equation: 



<!-- Start of picture text -->
K N<br>max bi,jRi,j (7)<br>∑∑<br>i =1 j =1<br><!-- End of picture text -->

subject to 



<!-- Start of picture text -->
K N K<br>y = hi,j αi,jPtotxi,j +  Noi,j (1) bk,n = 1 , bk,n ∈ 0 ,  1 (7a)<br>∑∑ i =1 j =1 ∑ k =1<br><!-- End of picture text -->

654 

Authorized licensed use limited to: NATIONAL INSTITUTE OF TECHNOLOGY KURUKSHETRA. Downloaded on December 18,2024 at 09:59:26 UTC from IEEE Xplore.  Restrictions apply. 



<!-- Start of picture text -->
Case-1: When Users/Devices are equal in Case-2: When Users/Devices are not equal in<br>opposite quadrature opposite quadrature<br>U1<br>U10<br>Base Station Base Station<br>n<br>User-1<br>Paired Users<br>(U10) oLn<br><!-- End of picture text -->

Fig. 2. Quadrature Near-Far User Pairing. 



<!-- Start of picture text -->
N<br>bk,n = 2 , bk,n, ∀k ∈ K =  N/ 2 (7b)<br>∑<br>n =1<br>N<br>αi,j = 1 (7c)<br>∑<br>j =1<br>Ri, 2 ≥ Rmin 2 , Ri, 1 ≥ R min 1 (7d)<br><!-- End of picture text -->

where _bi,j_ is the binary variable for sub-channel allocation. 7 _a_ and 7 _b_ ensure that each user-1 and user-2 are allocated to each sub channel and maximum 2 users are allocated per sub-channel. 7 _c_ define the sum of total power allocated coefficient to both users within sub channel is 1. 7 _d_ defines the minimum rate constraints for near and far user. User Mobility is calculated based on the euclidean distance between random current coordinates and next coordinates position after a fixed specific time interval [33]. 

## _A. Quadrature Near-Far User Pairing Strategy_ 

For user pairing problem, there are various user pairing schemes such as random user pairing (RA) scheme, nearmiddle (NM) scheme, and near-far (NF) scheme. In random user pairing scheme, users are randomly paired within the sub-channel without considering the difference between the fading coefficient or distance among paired users. However, in near-far scheme, near users are paired with far users whereas in near-middle scheme, users are divided into two groups and maximum of both groups are paired [36], [37]. To maximize the performance of NOMA system, paired users 

should have maximum difference in fading coefficient or power allocation between users so that users can be decoded easily. For efficient user pairing, we are proposing a quadrature near-far user pairing scheme. In quarter near-far user pairing scheme, users are divided into four quarter or groups according to their locations with base station at the center. Now, group-1 user will be paired with group-3 (opposite quarter group element) and group-2 user will be paired with group4 users as illustrated in 2. After group pairing, remaining users can be directly paired with the other remaining users. For example, in case of 10 users, paired users are follows: _{_ ( _U_ 1 _, U_ 5) _,_ ( _U_ 6 _, U_ 4) _,_ ( _U_ 2 _, U_ 7) _,_ ( _U_ 10 _, U_ 3) _,_ ( _U_ 8 _, U_ 9) _}_ . 

## _B. Power Allocation Coefficients_ 

For a Im-SIC, we can determined the dynamic power allocation coefficient for downlink scenario after re-arranging the equations (3) and (4) as: 



<!-- Start of picture text -->
ϵak,a 2 kP, 1 totPtot|hk,|h 1 k|, 2 1 | + 2  σ 2 ≥ 2 Rmin 1 B − 1 (8)<br><!-- End of picture text -->



<!-- Start of picture text -->
ak,a 1 Pk,tot 2 P|tothk,|h 2 |k 2 , 2+ | 2  σ 2 ≥ 2 Rmin 2 B − 1 (9)<br><!-- End of picture text -->

After re-arranging the equations (8) and (9), we can determine the _αk,_ 1 and _αk,_ 2 as: 



<!-- Start of picture text -->
Rmin 1<br>B<br>− 1)[ ϵPtot|hk, 1 | 2 +  σ 2 ]<br>αk, 1 ≥ (2 Rmin 1 (10)<br>Ptot|hk, 1 | 2 [1 + (2 B − 1) ϵ ]<br><!-- End of picture text -->

655 

Authorized licensed use limited to: NATIONAL INSTITUTE OF TECHNOLOGY KURUKSHETRA. Downloaded on December 18,2024 at 09:59:26 UTC from IEEE Xplore.  Restrictions apply. 



<!-- Start of picture text -->
Rmin 1<br>B<br>− 1)[ Ptot|hk, 2 | 2 +  σ 2 ]<br>αk, 2 ≥ (2 Rmin 1 (11)<br>Ptot|hk, 2 | 2 [1 + (2 B − 1)]<br><!-- End of picture text -->

Using lower bound conditions on the power allocation coefficients within the sub-channel, we can determine the minimum transmission rate the paired users can achieved which ultimately increase the overall achievable system capacity. 

## IV. SIMULATION RESULT 

In this section, simulation results are presented using MATLAB 2019b to verify the performance of NOMA system under Im-SIC conditions. Unless otherwise stated, the default parameters are given in table _I_ . For comparison purposes, 

TABLE I 

SIMULATION PARAMETERS 

|**Parameter**|**Value**|
|---|---|
|Number of Users, N|10|
|Carrier Frequency, f|1 GHz|
|AWGN Spectral Density, _No_|_−_174 dBm/Hz|
|Path loss exponent, _χ_<br>Altitude, H|3_._76<br>500 meters|
|Bandwidth, BW|10 MHz|
|Transmit Power, _Ptot_|46 dBm<br>|
|Error Propagation, _ϵ_|10_x_10<sup>_−_6</sup>|
|Iteration, iter|1e3|



we have considered random pairing, near-far pairing and our proposed Q-NF pairing. With the increase in transmit power, overall-BER decrease linearly as shown in fig. 3. The proposed Q-NF pairing scheme has almost same decrease in outageBER, however, with optimized power allocation coefficient, it has lower bit error rate than the other schemes. In terms of sum-rate capacity, proposed Q-NF pairing scheme achieves higher total sum-rate capacity than the other pairing schemes in presence of both p-SIC and Im-SIC conditions as illustrated in fig. 4. Similarly, with increase in number of devices, our proposed Q-NF pairing scheme with optimized power allocation coefficient outperforms the other pairing schemes as depicted in fig. 5. This is due to the effective user pairing as well as optimized power allocation coefficients. The impact of increase in number of devices on the outage probability is illustrated in fig. 6. In case of perfect-SIC conditions, our proposed Q-NF pairing scheme have less outage probability than the other pairing schemes. However, in case of ImperfectSIC conditions, initially our proposed schemes have higher outage probability but with the increased in number of devices our proposed scheme shows lesser outage probability than the other schemes. Our proposed scheme performs better than the other pairing schemes in terms of bit error rate, outage probability and total sum-rate capacity under both p-SIC and Im-SIC conditions. This is due to the effective Q-NF user pairing and optimum power allocation among the paired users. 

## V. CONCLUSION AND FUTURE SCOPE 

In this paper, we have investigated the performance analysis of PD-NOMA under Im-SIC conditions in terms of achievable 



<!-- Start of picture text -->
100<br>Random Pairing, DPA<br>NF Pairing, DPA<br>Proposed Q-NF Pairing, DPA<br>Proposed Q-NF Pairing, Optimized PA<br>10-1<br>10-2<br>Overa l  Bit E r or Rate<br>10-3<br>1040 10 20 30 40 50<br>Transmit power (in dBm)<br><!-- End of picture text -->

Fig. 3. Performance of overall BER v/s increase in transmitted power. 



<!-- Start of picture text -->
11<br>10 Random Pairing, DPA, Im-SIC,€-0.001<br>NF Pairing, DPA, Im-SIC,c-0.001<br>9  Proposed Q-NF Pairing, DPA, Im-SIC,€-0.001<br>Proposed Q-NF Pairing, Optimized PA, Im-SIC, c-0.001<br>Random Pairing, DPA, p-SIC, €-0<br>NF Pairing, DPA, p-SIC, €-0<br>Proposed Q-NF Pairing, DPA, p-SIC,€-0<br>Proposed Q-NF Pairing, Optimized PA, p-SIC, ε-0<br>Achievable Total C a pcity (Mbps)<br>10 20 30 40 50<br>Transmitted power (in dBm)<br>Fig. 4. Achievable total sum-rate capacity v/s transmit power in presence<br>p-SIC and Im-SIC respectively.<br>11<br>10 Random Pairing, DPA, Im-SIC,€-0.001<br>NF Pairing, DPA, Im-SIC,e-0.001<br>Proposed Q-NF Pairing, DPA, Im-SIC,€-0.001<br>Proposed Q-NF Pairing, Optimized PA, Im-SIC,c-0.001<br>— Random Pairing, DPA, p-SIC, €-0<br>- NF Pairing, DPA, p-SIC, €-0<br>Proposed Q-NF Pairing, DPA, p-SIC,€-0<br>Proposed Q-NF Pairing, Optimized PA, p-SIC, €-0<br>3<br>Achievable Total C a pcity (Mbps)<br>2<br>10 15 20 25 30 35 40 45 50<br>Increase number of devices<br><!-- End of picture text -->

Fig. 4. Achievable total sum-rate capacity v/s transmit power in presence of p-SIC and Im-SIC respectively. 

Fig. 5. Impact of number of devices on the achievable total sum-rate capacity in presence of p-SIC and Im-SIC respectively. 

656 

Authorized licensed use limited to: NATIONAL INSTITUTE OF TECHNOLOGY KURUKSHETRA. Downloaded on December 18,2024 at 09:59:26 UTC from IEEE Xplore.  Restrictions apply. 



<!-- Start of picture text -->
100<br>10-1<br>Random Pairing, DPA, Im-SIC,c-0.001<br>NF Pairing, DPA, Im-SIC,€-0.001<br>Outage Probab i lty Proposed Q-NF Pairing, DPA, p-SIC,e-0.001<br>Proposed Q-NF Pairing, Optimized PA, p-SIC, c-0.001<br>Random Pairing, DPA p-SIC, €-0<br>NF Pairing, DPA, p-SIC,€-0<br>Proposed Q-NF Pairing, DPA, p-SIC,€-0<br>Proposed Q-NF Pairing, Optimized PA, p-SIC, €-0<br>10-510 15 20 25 30 35 40 45 50<br>With increase number of devices<br><!-- End of picture text -->

Fig. 6. Impact of number of devices on the outage probability in presence of p-SIC and Im-SIC respectively. 

sum-rate capacity, outage probability and bit error rate. Under Im-SIC conditions, impact of user mobility and user switching can not be ignored while selecting the power allocation coefficient. Our proposed Q-NF user pairing scheme and power allocation strategy perform better than the other user pairing and power allocation strategy which helps us to make our NOMA based IoT system energy efficient. The lower bound conditions on the paired NOMA users also help us to obtain the optimum power allocation coefficients. In future, we will extend our work to reduce the computational complexity of the NOMA system. 

## VI. CONFLICT OF INTEREST 

The authors declare no conflict of interest. 

## VII. EXTERNAL FUNDING 

This research work is no funded by any external organization or institution. 

## REFERENCES 

- [1] J. Ding, M. Nemati, C. Ranaweera, and J. Choi, “IoT connectivity technologies and applications: A survey,” _IEEE Access_ , vol. 8, pp. 67 646–67 673, 2020. 

- [2] U. Ghafoor, M. Ali, H. Z. Khan, A. M. Siddiqui, and M. Naeem, “NOMA and future 5G & B5G wireless networks: A paradigm,” _Journal of Network and Computer Applications_ , vol. 204, p. 103413, 2022. [Online]. Available: https://www.sciencedirect.com/science/article/pii/S1084804522000728 

- [3] R. Abozariba, M. K. Naeem, M. Patwary, M. Seyedebrahimi, P. Bull, and A. Aneiba, “NOMA-Based Resource Allocation and Mobility Enhancement Framework for IoT in Next Generation Cellular Networks,” _IEEE Access_ , vol. 7, pp. 29 158–29 172, 2019. 

- [4] Z. Ding, “Evolution of NOMA Toward Next Generation Multiple Access Overview and Motivation NOMA in Ambient IoT,” _IEEE ComSoc_ , no. September, 2022. 

- [5] C. Zhang, P. Patras, and H. Haddadi, “Deep Learning in Mobile and Wireless Networking: A Survey,” _IEEE Communications Surveys and Tutorials_ , vol. 21, no. 3, pp. 2224–2287, 2019. 

- [6] A. H. Ngu, M. Gutierrez, V. Metsis, S. Nepal, and Q. Z. Sheng, “IoT Middleware: A Survey on Issues and Enabling Technologies,” _IEEE Internet of Things Journal_ , vol. 4, no. 1, pp. 1–20, 2017. 

- [7] X. Yue, Z. Qin, Y. Liu, S. Kang, and Y. Chen, “A unified framework for Non-Orthogonal Multiple Access,” _IEEE Transactions on Communications_ , vol. 66, no. 11, pp. 5346–5359, 2018. 

- [8] O. Kucur, G. Karabulut Kurt, M. Z. Shakir, and I. S. Ansari, “A Tutorial on Nonorthogonal Multiple Access for 5G and beyond,” _Wireless Communications and Mobile Computing_ , vol. 2018, 2018. 

- [9] Y. Tao, L. Liu, S. Liu, and Z. Zhang, “A survey: Several technologies of non-orthogonal transmission for 5G,” _China Communications_ , vol. 12, no. 10, pp. 1–15, 2015. 

- [10] A. Akbar, S. Jangsher, and F. A. Bhatti, “NOMA and 5G emerging technologies: A survey on issues and solution techniques,” _Computer Networks_ , vol. 190, no. February, p. 107950, 2021. [Online]. Available: https://doi.org/10.1016/j.comnet.2021.107950 

- [11] A. Jehan and M. Zeeshan, “Comparative Performance Analysis of CodeDomain NOMA and Power-Domain NOMA,” _Proceedings of the 2022 16th International Conference on Ubiquitous Information Management and Communication, IMCOM 2022_ , 2022. 

- [12] S. M. Islam, N. Avazov, O. A. Dobre, and K. S. Kwak, “Power-Domain Non-Orthogonal Multiple Access (NOMA) in 5G Systems: Potentials and Challenges,” _IEEE Communications Surveys and Tutorials_ , vol. 19, no. 2, pp. 721–742, 2017. 

- [13] M. A. M. Kaaffah and I. Iskandar, “Power Allocation Effect on Capacity of Single Carrier Power Domain Non-Orthogonal Multiple Access (NOMA),” _Proceeding of 2021 7th International Conference on Wireless and Telematics, ICWT 2021_ , 2021. 

- [14] M. Rebhi, K. Hassan, K. Raoof, and P. Charge, “Sparse Code Multiple Access: Potentials and Challenges,” _IEEE Open Journal of the Communications Society_ , vol. 2, no. June, pp. 1205–1238, 2021. 

- [15] Z. Liu and L. L. Yang, “Sparse or Dense: A Comparative Study of Code-Domain NOMA Systems,” _IEEE Transactions on Wireless Communications_ , vol. 20, no. 8, pp. 4768–4780, 2021. 

- [16] L. Dai, B. Wang, Y. Yuan, S. Han, C. L. I, and Z. Wang, “Non-orthogonal multiple access for 5G: Solutions, challenges, opportunities, and future research trends,” _IEEE Communications Magazine_ , vol. 53, no. 9, pp. 74–81, 2015. 

- [17] A. Akbar, S. Jangsher, and F. A. Bhatti, “NOMA and 5G emerging technologies: A survey on issues and solution techniques,” may 2021. 

- [18] M. F. Kader, M. B. Shahab, and S. Y. Shin, “Exploiting Non-Orthogonal Multiple Access in Cooperative Relay Sharing,” _IEEE Communications Letters_ , vol. 21, no. 5, pp. 1159–1162, 2017. 

- [19] Y. Wang, B. Ren, S. Sun, S. Kang, and X. Yue, “Analysis of nonorthogonal multiple access for 5G,” _China Communications_ , vol. 13, no. 10, pp. 52–66, 2016. 

- [20] Y. Dursun, K. Wang, and Z. Ding, “Secrecy sum rate maximization for a MIMO-NOMA uplink transmission in 6G networks,” _Physical Communication_ , vol. 53, p. 101675, 2022. [Online]. Available: https://doi.org/10.1016/j.phycom.2022.101675 

- [21] Q. Sun, S. Han, I. Chin-Lin, and Z. Pan, “On the Ergodic Capacity of MIMO NOMA Systems,” _IEEE Wireless Communications Letters_ , vol. 4, no. 4, pp. 405–408, 2015. 

- [22] Y. Dursun, F. Fang, and Z. Ding, “Hybrid NOMA based MIMO offloading for mobile edge computing in 6G networks,” _China Communications_ , vol. 19, no. 10, pp. 12–20, 2022. 

- [23] M. A. Ahmed, A. Baz, and C. C. Tsimenidis, “Performance analysis of NOMA systems over Rayleigh fading channels with successiveinterference cancellation,” _IET Communications_ , vol. 14, no. 6, pp. 1065–1072, 2020. 

- [24] Z. Zhang, H. Sun, and R. Q. Hu, “Downlink and uplink non-orthogonal multiple access in a dense wireless network,” _IEEE Journal on Selected Areas in Communications_ , vol. 35, no. 12, pp. 2771–2784, 2017. 

- [25] M. Bello, A. Chorti, I. Fijalkow, W. Yu, and L. Musavian, “Asymptotic Performance Analysis of NOMA Uplink Networks under Statistical QoS Delay Constraints,” _IEEE Open Journal of the Communications Society_ , vol. 1, no. September, pp. 1691–1706, 2020. 

- [26] F. Kara and H. Kaya, “BER performances of downlink and uplink NOMA in the presence of SIC errors over fading channels,” _IET Communications_ , vol. 12, no. 15, pp. 1834–1844, 2018. 

- [27] S. Thapar, D. Mishra, and R. Saini, “Untrusted NOMA with Imperfect SIC: Outage Performance Analysis and Optimization,” _IEEE Wireless Communications and Networking Conference (WCNC)_ , pp. 1993–1998, 2022. 

- [28] N. Madani and S. Sodagari, “Performance Analysis of Non-Orthogonal Multiple Access with Underlaid Device-to-Device Communications,” _IEEE Access_ , vol. 6, pp. 39 820–39 826, 2018. 

657 Authorized licensed use limited to: NATIONAL INSTITUTE OF TECHNOLOGY KURUKSHETRA. Downloaded on December 18,2024 at 09:59:26 UTC from IEEE Xplore.  Restrictions apply. 

- [29] M. Jain, S. Soni, N. Sharma, and D. Rawal, “Performance analysis at far and near user in NOMA based system in presence of SIC error,” _AEU - International Journal of Electronics and Communications_ , vol. 114, p. 152993, 2020. [Online]. Available: https://doi.org/10.1016/j.aeue.2019.152993 

- [30] T. Manglayev, R. C. Kizilirmak, Y. H. Kho, N. Bazhayev, and I. Lebedev, “NOMA with imperfect SIC implementation,” _17th IEEE International Conference on Smart Technologies, EUROCON 2017 - Conference Proceedings_ , no. July, pp. 22–25, 2017. 

- [31] Z. Ding, Z. Yang, P. Fan, and H. V. Poor, “On the performance of non-orthogonal multiple access in 5G systems with randomly deployed users,” _IEEE Signal Processing Letters_ , vol. 21, no. 12, pp. 1501–1505, 2014. 

- [32] I. Azam, M. B. Shahab, and S. Y. Shin, “Role switching and power allocation technique for mobile users in non-orthogonal multiple access,” _Physical Communication_ , vol. 43, p. 101179, 2020. [Online]. Available: https://doi.org/10.1016/j.phycom.2020.101179 

- [33] B. Narottama and S. Y. Shin, “Dynamic Power Allocation for NonOrthogonal Multiple Access with User Mobility,” _2019 IEEE 10th Annual Information Technology, Electronics and Mobile Communication Conference, IEMCON 2019_ , no. 1, pp. 442–446, 2019. 

- [34] S. S. Rana, G. Verma, and O. P. Sahu, “Power Allocation for Nonorthogonal Multiple Access (PA-NOMA) Strategy Under Rayleigh Fading Channel and User Mobility,” _Lecture Notes in Networks and Systems_ , vol. 685, pp. 55–63, 2023. 

- [35] S. Thapliyal, R. Pandey, and C. Charan, “NOMA-based UAV system under finite blocklength regime with analysis in Rician fading channel,” _Digital Signal Processing: A Review Journal_ , vol. 120, pp. 1–15, jan 2022. 

- [36] C. Yuan, W. Ni, K. Zhang, J. Bai, J. Shen, and A. Jamalipour, “User pairing and power allocation in untrusted multiuser noma for internet of things,” _IEEE Internet of Things Journal_ , vol. 10, no. 15, pp. 13 155– 13 167, 2023. 

- [37] X.-T. Dang, M. T. P. Le, H. V. Nguyen, S. Chatzinotas, and O.-S. Shin, “Optimal user pairing approach for noma-based cell-free massive mimo systems,” _IEEE Transactions on Vehicular Technology_ , vol. 72, no. 4, pp. 4751–4765, 2023. 

658 

Authorized licensed use limited to: NATIONAL INSTITUTE OF TECHNOLOGY KURUKSHETRA. Downloaded on December 18,2024 at 09:59:26 UTC from IEEE Xplore.  Restrictions apply. 

