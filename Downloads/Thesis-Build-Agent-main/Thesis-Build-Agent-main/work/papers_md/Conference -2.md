# **Power Allocation for Non-orthogonal Multiple Access (PA-NOMA) Strategy Under Rayleigh Fading Channel and User Mobility** 



### **Sandeep Singh Rana, Gaurav Verma, and O. P. Sahu** 

- 1 **Abstract** Non-orthogonal multiple access (NOMA) has been envisaged as a 2 promising 5G technique to meet the demand of massive machine type communica3 tion (mMTC) devices. However, designing NOMA system required a proper study 

- 4 of user mobility, imperfect successive interference cancellation (Im-SIC), and user 5 switching. To represent the real-time conditions, users are free to move in any direc6 tion with uniform speed with respect to base station. Mobility of the users violates 7 the basic channel gain conditions of the NOMA users. To maintain the channel 8 gain conditions, minimum outage probability and minimum fairness index of the 9 individual cell edge users are taken into consideration. The performance of dynamic 

- 10 power allocation strategy is compared with fixed power allocation. Simulation results 11 show that sum-rate capacity, average bit error rate and fairness index for DPA-NOMA 12 performs better than the FPA-NOMA for multiple users under random user mobility. 13 It also concluded that user mobility has a significant effect on the PA-NOMA strategy 14 for multiple users in terms of sum-rate capacity, average bit error rate, and fairness 15 index. 

- 16 **Keywords** Fairness index · PA-NOMA · Imperfect SIC · Rayleigh fading · User 17 mobility · User switching 

18 

## **1 Introduction** 

- 19 To meet the tremendous demand of high data transmission rates and spectral effi20 ciency have put a performance pressure on mobile and wireless communication. With 21 the addition of user mobility make this task more difficult to achieve [1]. Convention22 ally [2], various orthogonal multiple access techniques have been successfully imple23 mented to the existing wireless network. In orthogonal multiple access, data trans24 mission from the multiple users is achieved by assigning subsets of time–frequency 

> S. S. Rana (B) · G. Verma · O. P. Sahu 

> Department of Electronics and Communication, NIT- Kurukshetra, Haryana 136119, India e-mail: sandeeprana502@gmail.com 

> © The Author(s), under exclusive license to Springer Nature Singapore Pte Ltd. 2023 K. V. Arya et al. (eds.), _Proceedings of 7th ASRES International Conference on Intelligent Technologies_ , Lecture Notes in Networks and Systems 685, https://doi.org/10.1007/978-981-99-1912-3_5 



55 

**538737_1_En_5_Chapter** <u>✓</u> TYPESET DISK LE <u>✓</u> CP Disp.: **13/6/2023** Pages: **63** Layout: **T1-Standard** 

56 

S. S. Rana et al. 

- 25 resources to different users. But these are insufficient to address the increasing 

- 26 demand for high data rates and high spectral efficiency out of the limited avail- 

- 27 ability of radio spectrum [3–5]. To overcome these issues, NOMA is a prominent 

- 28 technique to achieve high throughput and supporting a large number of users [6, 7]. 

- 29 The basic idea of NOMA is to serve multiple users over the same radio frequency 30 resource block [8]. The various NOMA techniques have been proposed on how to 

- 31 realize NOMA such as power-domain NOMA, interleave division multiple access 32 (IDMA), or sparse code multiple access (SCMA) [9, 10]. In power-domain NOMA, 

- 33 users are allocated different power levels according to their channel characteristics 

- 34 and location w.r.t. the base station [11]. With the evolution of 5G techniques, NOMA 

- 35 is adopted to increase the spectral efficiency and maximizing the sum-rate capacity 

- 36 of the system. NOMA can be adaptively configured to satisfy the diverse services and 

- 37 applications which make it suitable to be used for future 5G networks and beyond. 38 The general framework for the different NOMA schemes, application requirements, 39 prototype, and future research directions are specified in 3<sup>rd</sup> generation partnership 40 project (3GPP) standard [12, 13]. The authors have proposed a unified model for the 41 comprehensive literature survey on implementation aspects and related open issues 42 of NOMA system [14–17]. Ding et al. [18] investigated the ergodic sum rate and 43 outage performance of NOMA in a downlink scenario with random deployment 44 of users. They found that when the user’s rate and power coefficients are carefully 45 chosen, NOMA users can achieve better outage performance compare to the conven46 tional orthogonal multiple access techniques. In [19], authors proposed an optimized 47 power role switching non-orthogonal multiple access (OPRS-NOMA) for mobile 48 users under a random waypoint mobility model. Based on channel gain conditions, 49 role of near cell users and far cell users are interchanged. Furthermore, a bisection 50 power optimization technique is applied to maximize the average sum-rate capacity. 51 In [20], authors proposed a dynamic power allocation (DPA) strategy to maximize 52 the sum-rate capacity of the overall system. In doing so, authors have considered the 53 perfect SIC constraints and while ignoring the issues of multiple users switching. 54 However, to the best of our knowledge, most of the work in power allocation ignores 55 the Im-SIC, user mobility, and user switching conditions for the practical applications 56 of PD-NOMA. In this paper, the dynamic power allocation (DPA) and fixed power 57 allocation (FPA) strategies are considered to discuss the effect of user mobility under 58 rician fading channel on the sum-rate capacity, bit error rate, and fairness index of 59 the system. The key contributions of this paper can be summarized as: 

- 60 • Constraints such as Im-SIC, transmit power coefficient, fairness index, etc. are 61 presented for DPA-NOMA and FPA-NOMA systems. 

- 62 • Power Allocation Strategies under user mobility are performed to analyze the 63 performance of NOMA system in terms of sum-rate capacity, fairness index, and 64 bit error rate. 



**538737_1_En_5_Chapter** <u>✓</u> TYPESET DISK LE <u>✓</u> CP Disp.: **13/6/2023** Pages: **63** Layout: **T1-Standard** 

57 

Power Allocation for Non-orthogonal Multiple Access (PA-NOMA) … 

#### 65 

## **2 System Model and Problem Formulation** 

- 66 Let us consider a downlink system in which base station transmitted a superposition 67 signal to all the N NOMA users [6, 21]. Each users decode its own signal consid68 ering signal of other lower power coefficient users as interference or noise using 69 successive interference cancellation (SIC) process. However, user with the highest 70 power coefficient will decode it signal directly without performing SIC process. The 71 superposition signals of N NOMA users transmitted from the base station can be 72 written as: 

**7** 34 



<!-- Start of picture text -->
x = � iN =1 xi ∗ √ αi ∗ Pt (1)<br><!-- End of picture text -->

75 where xi is the information contained by i<sup>th</sup> user, _Pt_ is the total transmitted power 76 of the base station and αi is the power allocation coefficient to i<sup>th</sup> user. The received 77 signal at the kth users can be expressed as: 

#### **7** 89 



<!-- Start of picture text -->
yk =  hk ∗ � iN =1 xi (t)  ∗ √ αi ∗ Pt +  No (2)<br><!-- End of picture text -->

80 Without the loss of generality, channel gains are assumed to be ordered as 81 | _h_ 1|<sup>2</sup> ≤| _h_ 2|<sup>2</sup> ≤· · · ≤| _h N_ |<sup>2</sup> Where, hk is channel coefficient of the kth user and 82 No is the additive white gaussian noise (AWGN) power. Channel gain conditions 83 are considered as an independent and identical distribution Rician fading with mean 84 μ and variance σ<sup>2</sup> , which simplifies to Rayleigh fading when μ = 0. At each user, 85 the successive interference cancellation (SIC) process is used to decode the instan86 taneous signal to interference and noise ratio (SINR). For k<sup>th</sup> user, where k ϵ [1, N], 87 the SINR can be expressed as follows: 

#### **8** 89 



<!-- Start of picture text -->
αk | hk | 2<br>Rk = log2 ( 1 + ) (3)<br>� iN = k +1 αi | hi |2 +  No<br><!-- End of picture text -->

90 However, this is the case when there is perfect SIC. In case of Im-SIC, there will be 91 residue of previously decoded users i.e., from 1 to k users which caused interference 92 leads to the problem of SIC errors. Considering the residues of previously decoded 93 users due to SIC errors, the SINR for k<sup>th</sup> user can be expressed as follows: 

**9** 45 



<!-- Start of picture text -->
αk | hk | 2<br>Rk = log2 ( 1 + ) (5)<br>� iN = k +1 αi | hi |2 +  No  + � i k = − 1 1 ε  ∗ αi | hi |2 +  No<br><!-- End of picture text -->

96 where E is the fraction of residue of previously decoded users left due to Im-SIC 97 error assuming that decoding order will remain the same. When E is zero, it means 



**538737_1_En_5_Chapter** <u>✓</u> TYPESET DISK LE <u>✓</u> CP Disp.: **13/6/2023** Pages: **63** Layout: **T1-Standard** 

58 

S. S. Rana et al. 

98 there is no residue of previously decoded users i.e., signal is perfectly decoded or in 99 simple words, when SIC is perfect. 

100 

## **_2.1 Problem Formulation_** 

101 An overall goal of the problem is to maximize the sum-rate capacity under user 102 mobility. For doing so, the power allocation coefficient should be carefully chosen as 103 well as satisfy the minimum transmission rate for the far/edge user. Mathematically, 104 it can be expressed as: 

**10** 56 



<!-- Start of picture text -->
Max ( � iN =1 RN ) (5)<br><!-- End of picture text -->

**10** 78 



<!-- Start of picture text -->
w . r . t .α 1 +  α 2 +  α 3 +  . . . . . .  +  α N . = 1 (5.1)<br><!-- End of picture text -->

**1** 0910 



<!-- Start of picture text -->
α 1 ≥ α 2 ≥ α 3 ≥ . . . . . .  ≥ α N (5.2)<br><!-- End of picture text -->

**11** 12 



<!-- Start of picture text -->
α N > (( 2 R − 1 ) � iN =−11 αi ) (5.3)<br><!-- End of picture text -->

113 here, R is the minimum transmission rate for the far/edge user. αk is the power 114 allocation coefficient for kth users such that sum of power allocation coefficient is 115 equal to one. For simplicity, power allocation coefficients are arranged in decreasing 116 order according to the constraint 6.2. Constraint 6.3 maintains the fairness among the 117 users. Fairness index helps us to determine how fair the system capacity is distributed 118 among the adjacent users is calculated using the equation given below [22, 23]: 

118 

**1** 1920 



<!-- Start of picture text -->
( � i N =1 Ri ) 2<br>Fmin = (7)<br>N ∗ ( � i N =1 Ri ) 2<br><!-- End of picture text -->

121 Fairness index can be ensured by controlling the power allocation among the 122 adjacent users. Initially [20, 24], users are distributed randomly around the base 123 station within the cell radius (D). The initial position of a user equipment (UEn) at 124 time instant t = 0 is taken as [XUE,N,0, YUE,N,0] with BS at [0, 0]. The next positions 125 or coordinates of the UEn are calculated using the previous position with the help of 126 the expression given below: 

123 

126 

**12** 78 



<!-- Start of picture text -->
XUE , N , t+1= XUE , N , t + dBS−UE , N , t , t+1 ∗ cos � θ N , t , t+1� (8)<br><!-- End of picture text -->



**538737_1_En_5_Chapter** <u>✓</u> TYPESET DISK LE <u>✓</u> CP Disp.: **13/6/2023** Pages: **63** Layout: **T1-Standard** 

59 

Power Allocation for Non-orthogonal Multiple Access (PA-NOMA) … 

**1** 2930 



<!-- Start of picture text -->
YUE , N , t+1 = YUE , N , t + dBS−UE , N , t , t+1 ∗ sin � θ N , t , t+1� (9)<br><!-- End of picture text -->

131 where (XUE,N,t, YUE,N, t) donates the previous position of the user n at time (t) and 132 dUE,N,t,t+1 is the euclidean distance between new position at time instant (t + 1) and 133 previous position at time instant (t) [20]. The algorithm 1 shows the user mobility 134 strategies followed to perform the simulation. 

**Algorithm 1:** User mobility strategy **Input:** Consider the N users. Initial position of UEn is (XUE,N,0, YUE,N,0) at time instant t. Uniform Speed: [Sn_min, Sn_max] 

135 

Distance between BS and UEN at time instant (t) is calculated using Euclidean distance formula: 

Next coordinates of the UEN at time instant (t+1) is computed using the equation 8 and 9. 

136 The channel gain characteristics varies with the change in positions of the users 137 w.r.t. base station [25, 26]. To fulfill the requirements of NOMA system, we allo138 cate more power to far users and less power to near users (i.e., users with the worst 139 channel gain coefficients shall get the higher power share) [27]. For the conventional 140 FPA-NOMA system, power allocation coefficients are fixed throughout the simula141 tion. Whereas in DPA-NOMA system, selections of power allocation coefficient are 142 dynamic and satisfy the constraints of Eq. 6. While allocating transmitting power to 143 the users, the change in position of the near and far user (i.e., user switching condi144 tion) is also taken into consideration [28]. User switching condition means that the 145 near user became the far user and the far user became the near user. 

138 139 140 

146 

## **3 Simulation Results** 

147 

148 

149 

150 

151 

152 153 154 155 156 

For simplicity, it is considered that the users UE1 and UE2 are moving with uniform speed and in any direction w.r.t. base station (BS) within the cell radius of 100 m. Unless other stated, the simulation parameters are defined in Table 1. 

For conventional FPA-NOMA system, we have taken fixed power allocation coefficient as [0.75 0.25]. However, in case of DPA-NOMA system, dynamic power allocation coefficients are selected dynamically such that they will satisfy the 6.1, 6.2 and 6.3 constraints of Eq. 6. The comparison between the achievable sum-rate capacity v/s total transmit power is shown in the Fig. 1. With the increase in transmit power, the total sum-rate capacity of the system will increase and dynamic power allocation strategy performs better than the fixed power allocation strategy. 



**538737_1_En_5_Chapter** <u>✓</u> TYPESET DISK LE <u>✓</u> CP Disp.: **13/6/2023** Pages: **63** Layout: **T1-Standard** 

60 

S. S. Rana et al. 

|**Table 1** Simulation<br>Parameters<br>Parameter<br>Value|
|---|
|Bandwidth<br>1 MHz|
|<br>Rate<br>1 bps/Hz|
|<br>Channel Model<br>Rayleigh Fading|
|<br>Cell Radius<br>100 m|
|<br>Path loss exponent<br>4|
|<br>Noise Power Spectral Density(No)<br>−174 dBm/Hz|
|<br>Transmit Power (Pt)<br>14–50 dBm|
|<br>Message Length (Packets)<br>100|
|<br>Epsilon (E)<br>0|
|**PR**<br>20<br>-Conv-FPA-NOMA with Mobility<br>DPA-NOMA with Mobility<br> <br>15|
|**ECTED**<br>Average sum-rate c**a**pcity (bps/Hz)<br><br>10<br>5<br><br><br><br><br><br><br><br>|
|<br>15<br>20<br>25<br>30<br>35<br>40<br>45<br>50<br>Transmit Power(S/N)dBm|



**Fig. 1** Transmit Power v/s Achievable sum-rate capacity (bps/Hz) 

157 Figure 2 shows the comparison between average bit error rate v/s total transmit 158 power in dBm. For DPA-NOMA, bit error rate varies with the positions of the UEs 159 but it is always less than the FPA-NOMA bit error rate which validate the results 160 summarized in the Fig. 1. The fairness index for the DPA-NOMA and FPA-NOMA 161 system is illustrated in Fig. 3. Fairness index for DPA-NOMA system is always 162 higher than the FPA-NOMA system. It is also concluded that in case of mobility, 163 DPA-NOMA performs better than FPA-NOMA in terms of bit error rate, sum-rate 164 capacity and fairness index. 



> **538737_1_En_5_Chapter** ~~□~~ <u>✓</u> TYPESET ~~<u>□</u>~~ DISK ~~<u>□</u>~~ LE ~~<u>□</u>~~ <u>✓</u> CP Disp.: **13/6/2023** Pages: **63** Layout: **T1-Standard** 

61 

Power Allocation for Non-orthogonal Multiple Access (PA-NOMA) … 



<!-- Start of picture text -->
0.5<br>Conv-FPA-NOMA-BER<br>0.48 DPA-NOMA-BER<br>0.46<br>0.44<br>0.42<br>0.4<br>Average Bit E r or Rate<br>0.38<br>0.36<br>15 20 25 30 35 40 45 50<br>Transmit power(P in dBm)<br>Fig. 2 Transmit Power (dBm) v/s Average bit Error Rate<br>1<br>0.95 Conv-FPA-NOMA(Fairness Index)<br>DPA-NOMA(Fairness Index)<br>0.9<br>0.85<br>0.8<br>0.75<br>0.7<br>0.65<br>Achievable Fairne s  (bps/Hz) 0.6<br>ooOO<br>0.55<br>30000000000<br>5 10 15 20 25 30<br>No. of Time instants locations<br>UNCORRECTED PROOF<br><!-- End of picture text -->



<!-- Start of picture text -->
Fig. 3 Number of Time Instants locations v/s Fairness Index<br><!-- End of picture text -->



**538737_1_En_5_Chapter** <u>✓</u> TYPESET ~~<u>□</u>~~ DISK LE <u>✓</u> CP Disp.: **13/6/2023** Pages: **63** Layout: **T1-Standard** 

62 

S. S. Rana et al. 

165 

## **4 Conclusion** 

- 166 In this paper, dynamic power allocation strategy for a rayleigh fading channel under 167 random user mobility is proposed for a NOMA system. Under power allocation 168 coefficient constraints, the DPA-NOMA system always outperforms the FPA-NOMA 169 system. The sum-rate capacity of DPA-NOMA is much higher than the FPA-NOMA 170 sum-rate capacity. The sum-rate capacity is highest when the transmitted power is 171 50 dBm (i.e., 13.5467 bps/Hz in case of DPA and 7.0856 bps/Hz in case of FPA). 172 The fairness index is also higher for DPA-NOMA. The average bit error rate varies 173 due to continuously change in positions of user equipment from the base station. 174 However average bit error rate is improved by 3.36% in case of DPA-NOMA over 175 FPA-NOMA. The effect of user clustering on the system capacity and bit error rate is 176 kept for the future research work. Moreover, user pairing problem and SIC ordering 177 challenges will be taken into consideration. 

178 

## **References** 

- 179 1. Lin B, Tang X, Ghassenlooy Z (2019) A power domain sparse code multiple access scheme 180 for visible light communications. IEEE Wirel Commun 9(1):61–64 

- 181 2. Wang P, Xiao J, Ping L (2006) Comparison of orthogonal and non-orthogonal approaches to 182 future wireless cellular systems. IEEE Veh Technol Mag 1(3):4–11 

- 183 3. Verma G, Sahu OP (2018) Intelligent improvement in throughput of cognitive radio. Wirel Pers 184 Commun 99(3):1123–1140 

183 

- 185 4. Shi Z, Gao W, Zhang S, Liu J, Kato N (2020) Machine learning-enabled cooperative spectrum 186 sensing for non-orthogonal multiple access. IEEE Trans Wirel Commun 19(9):5692–5702 

- 185 

- 187 5. Kumar, Kumar K (2020) Multiple access schemes for Cognitive Radio networks: a survey. 188 Phys Commun. 38:100953–84 

- 187 

- 189 6. Wang Q, Zhang R, Yang LL, Hanzo L (2018) Non-orthogonal multiple access: a unified 190 perspective. IEEE Wirel Commun 25(2):10–16 

- 189 

- 191 7. Lee G, Cho D-H (2018) Performance improvement of NOMA scheme based on gain of narrow 192 and wide beams. IEEE Trans Veh Technol 67(8):7821–7825 

191 

- 193 8. Makki B, Chitti K, Behravan A, Alouini M-S (2020) A survey of NOMA: current status and 194 open research challenges. IEEE Open J Commun Soc 1:179–189 

193 

- 195 9. Akbar SJ, Bhatti FA (2021) NOMA and 5G emerging technologies: a survey on issues and 196 solution techniques. Comput Netw. 190:107950–90 

195 

- 197 10. Keating R, Ratasuk R, Ghosh A (2017) Investigation of non-orthogonal multiple access tech198 niques for future cellular networks. In: 2017 IEEE 86th Vehicular Technology Conference 199 (VTC-Fall), pp. 1–5 

- 200 11. Ismail S, D’Andreagiovanni F, Lakhief H, Imine Y (2020) Recent advances on 5G resource allo201 cation problem using PD-NOMA. In: 2020 International Symposium on Networks, Computers 202 and Communications (ISNCC), Montreal, QC, Canada 

- 203 12. Kader MF, Shahab MB, Shin SY (2017) Exploiting non-orthogonal multiple access in 204 cooperative relay sharing. IEEE Commun Lett 21(5):1159–1162 

- 205 13. Wang Y, Ren B, Sun S, Kang S, Yue X (2016) Analysis of non-orthogonal multiple access for 206 5G. China Commun 13(2):52–66 

- 207 14. Aldababsa M, Toka M, Gokceli S, Kurt GK, Kucur O (2018) A tutorial on Nonorthogonal 208 multiple access for 5G and beyond. Wirel Commun Mobile Comput 2018:1–24. https://doi. 209 org/10.1155/2018/9713450 



**538737_1_En_5_Chapter** <u>✓</u> TYPESET DISK LE <u>✓</u> CP Disp.: **13/6/2023** Pages: **63** Layout: **T1-Standard** 

63 

Power Allocation for Non-orthogonal Multiple Access (PA-NOMA) … 

- 210 15. Ahmed MA, Baz A, Tsimenidis CC (2020) Performance analysis of NOMA systems over 211 Rayleigh fading channels with successive interference cancellation. IET Commun 14(6):1065– 212 1072 

- 213 16. Zhang Z, Sun H, Hu RQ (2017) Downlink and uplink non-orthogonal multiple access in a 214 dense wireless network. IEEE J Sel Areas Commun 35(12):2771–2784 

- 215 17. Jain M, Soni S, Sharma N, Rawal D (2020) Performance analysis at far and near user in NOMA 216 based system in presence of SIC error. AEU - Int J Electron Commun 114:152993. https://doi. 217 org/10.1016/j.aeue.2019.152993 

- 218 18. Ding Z, Yang Z, Fan P, Poor HV (2014) On the performance of non-orthogonal multiple access 219 in 5G systems with randomly deployed users. IEEE Signal Process Lett 21(12):1501–1505 

- 220 19. Azam I, Shahab MB, Shin SY (2020) Role switching and power allocation technique for mobile 221 users in non-orthogonal multiple access. Phys Commun 43:101179. https://doi.org/10.1016/j. 222 phycom.2020.101179 

- 223 20. Narottama B, Shin SY (2019) Dynamic power allocation for non-orthogonal multiple access 224 with user mobility. In: IEEE 10th Annual Information Technology, Electronics and Mobile 225 Communication Conference (IEMCON), pp. 0442–0446 

- 226 21. Lee I-H, Jung H (2020) User selection and power allocation for Downlink NOMA systems with 227 quality-based Feedback in Rayleigh fading channels. IEEE Wirel Commun 9(11):1924–1927 

- 228 22. Manglayev T, Kizilirmak RC, Kho YH (2016) Optimum power allocation for non-orthogonal 229 multiple access (NOMA). In: IEEE 10th International Conference on Application of Informa230 tion and Communication Technologies (AICT) 

- 231 23. Salehi F, Neda N, Majidi M-H (2020) Max-min fairness in downlink non-orthogonal multiple 232 access with short packet communications. AEU - Int J Electron Commun 114:153028. https:/ 233 /doi.org/10.1016/j.aeue.2019.153028 

- 234 24. Althunibat S, Badarneh OS, Mesleh R (2019) Random waypoint mobility model in space 235 modulation systems. IEEE Commun Lett 23(5):884–887 

- 236 25. Aalo VA, Mukasa C, Efthymoglou GP (2015) Effect of mobility on the outage and BER perfor237 mances of digital transmission over Nakagami-M fading channels. IEEE Trans Veh Technol 238 65(4):2715–2721 

- 239 26. Yin Y, Peng Y, Liu M, Yang J, Gui G (2019) Dynamic user grouping-based NOMA over 240 Rayleigh fading channels. IEEE Access 7:110964–110971 

- 241 27. Yang Z, Ding Z, Fan P, AlDhahir N (2017) The impact of power allocation on cooperative 242 non-orthogonal multiple access with SWIPT. IEEE Trans Wirel Commun 16(7):4332–4343 

- 243 28. Rana SS, Verma G, Sahu OP (2022) Effect of user mobility under Rician fading on power allo244 cation for non-orthogonal multiple access (PA-NOMA) strategy. Int J Commun Netw Distrib 245 Syst. [In Communication] 



**538737_1_En_5_Chapter** <u>✓</u> TYPESET DISK LE <u>✓</u> CP Disp.: **13/6/2023** Pages: **63** Layout: **T1-Standard** 

