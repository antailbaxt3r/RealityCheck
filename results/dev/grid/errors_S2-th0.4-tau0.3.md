# Errors: S2-th0.4-tau0.3

## av-2473  gold=Supported  pred=NEE (0.68)  edge=-

**Claim:** The Boeing 737 Max 8, the type of plane that crashed in Ethiopia, continues to fly in the United States, despite the FAA saying "software updates are likely coming."

- [P1] gold None, tier None: Q: Did the FAA state that "software updates are likely coming" regarding the Boeing 737 Max 8?
A: Boeing has been working closely with the Federal Aviation Administration (FAA) on development, planning and certification of the software enhancement, and it will be deployed across the 737 MAX fleet in
- [P2] gold None, tier None: Q: What did the FAA do after the Lion 610 accident?
A: Issued FAA emergency Airworthiness Directive (AD) 2018-23-51 on November 7, 2018
- Validated that airplane maintenance and functional check instructions on Angle of Attack (AOA)
vane replacement were adequate
- Conducted simulator sessions to ve
- [P3] gold None, tier None: Q: Did any US airlines ground the 737 max 8?
A: No Voss said he thinks airlines that fly the 737 MAX 8 have been "doubling up on inspections of sensors" and making sure all pertinent information about the plane has been communicated to pilots. "And I would be in continuous communications with Boeing

**Cited:** []  **Error:** None

```
SC1 "The Boeing 737 Max 8 continues to fly in the United States." -> Supported (0.60; S=0.60 R=0.00): P1 irrelevant (tier 3) [metric: The passage covers only the software enhancement. It says nothing about whether the plane is still operating in the US.]; P2 irrelevant (tier 1) [other: The passage lists FAA actions taken after the Lion Air accident. It does not say whether the aircraft continues to fly in the US.]; P3 supports (tier 2)
SC2 "The FAA said software updates for the Boeing 737 Max 8 are likely coming." -> NEE (0.68; S=0.32 R=0.00): P1 supports (tier 3); P2 not_applicable (tier 1) [metric: The passage covers the emergency AD and MCAS reviews. It does not mention any statement that software updates are likely coming.]; P3 irrelevant (tier 2) [other: The passage does not mention any FAA statement about software updates.]
```

## av-0202  gold=Supported  pred=NEE (0.70)  edge=-

**Claim:** COVID Outbreak Discovered in Oregon Minks

- [P1] gold None, tier None: Q: Can Mink contract Covid_19?
A: Minks were infected following exposure from infected humans. Minks can act as a reservoir of SARS-CoV-2, passing the virus between them, and pose a risk for virus spill-over from mink to humans. People can then transmit this virus within the human population. Additi
- [P2] gold None, tier None: Q: Are minks susceptible to covid_19 ?
A: ink are highly susceptible to SARS-CoV-2, the virus that causes COVID-19. Pair this fact with the crowded, filthy conditions on fur farms, and a disastrous and deadly public health situation is inevitable.
- [P3] gold None, tier None: Q: Was COVID Outbreak Discovered in Oregon Minks?A
A: Mink on fur farms in Michigan, Oregon, Utah, and Wisconsin have tested positive for COVID-19. Research now shows that infected mink may contract the virus from humans and can transmit SARS-CoV-2 back to humans. This cycle has led to the developme

**Cited:** []  **Error:** None

```
SC1 "A COVID-19 outbreak was discovered among minks in Oregon." -> NEE (0.70; S=0.30 R=0.00): P1 not_applicable (tier 1) [entity: Passage discusses mink infection generally (Denmark-related WHO page), not an outbreak among minks in Oregon.]; P2 not_applicable (tier 3) [other: The passage covers mink susceptibility to SARS-CoV-2 in general and does not mention an outbreak in Oregon.]; P3 supports (tier 3)
```

## av-0689  gold=Refuted  pred=Supported (0.50)  edge=-

**Claim:** In the UK 118,000 care home residents had been tested for Covid-19 as of mid-May 2020

- [P1] gold None, tier None: Q: Where did 118, 000 as a number of tested individuals come from
A: It represents the number of tests that were registered and the number of individuals that were actually tested
- [P2] gold None, tier None: Q: What is the number of care home residents that have been tested for the virus
A: Residents in care homes	tested is 100,900
- [P3] gold irrelevant, tier None: Q: what was the global death toll for Covid 19 by mid 2020?
A: By April 11 2020 global death toll had reached 100.000

**Cited:** ['P1']  **Error:** None

```
SC1 "In the UK, 118,000 care home residents had been tested for Covid-19 as of mid-May 2020." -> Supported (0.50; S=0.50 R=0.00): P1 supports (tier 1, numbers match); P2 not_applicable (tier 1, numbers contradicts) [time: The passage reports a figure from statistics to 8 July 2020, not as of mid-May 2020. It may also cover only a specific testing route or region rather than all UK testing.]; P3 irrelevant (tier 2, numbers contradicts) [entity: The passage reports the global Covid-19 death toll in April 2020. It says nothing about testing of UK care home residents.]
```

## av-0227  gold=Refuted  pred=NEE (0.86)  edge=-

**Claim:** UNICEF stated that Coronavirus (COVID-19) is large in size where the cell diameter is 400-500 micro and for this reason any mask prevents its entry.

- [P1] gold None, tier None: Q: How big is the SARS-CoV-2 virus?
A: Member viruses of the family Coronaviridae are enveloped, 80–220 nm in size
- [P2] gold None, tier None: Q: Was this post from UNICEF?
A: No UNICEF does not issue coronavirus advisories on chat apps. We post updates and safety tips only on official verified UNICEF accounts and on  the official website:
- [P3] gold irrelevant, tier None: Q: Is there any mention of coronavirus/COVID-19 in the 2015 application?
A: No.

**Cited:** []  **Error:** None

```
SC1 "UNICEF stated that the coronavirus (COVID-19) is large in size, with a cell diameter of 400-500 micro." -> NEE (0.86; S=0.00 R=0.14): P1 not_applicable (tier 1, numbers contradicts) [entity: The passage reports the actual size of coronaviruses, not what UNICEF stated. It contradicts the claimed size, but it does not address UNICEF's statement.]; P2 refutes (tier 4); P3 irrelevant (tier 1) [entity: The passage is about a 2015 patent application not mentioning coronavirus. It says nothing about UNICEF or the virus's size.]
SC2 "UNICEF stated that, because of its large size, any mask prevents the entry of the COVID-19 coronavirus." -> NEE (0.86; S=0.00 R=0.14): P1 irrelevant (tier 1) [metric: The passage does not discuss masks or UNICEF.]; P2 refutes (tier 4); P3 irrelevant (tier 1) [entity: The passage is about a patent application. It does not address UNICEF statements or how well masks work.]
```

## av-2875  gold=Conflicting  pred=NEE (1.00)  edge=-

**Claim:** Raw manuka honey kills every bacteria scientists throw at it, including antibiotic-resistant superbugs.

- [P1] gold None, tier None: Q: Can Manuka honey kill every known bacteria?
A: To date, in vitro assays have found manuka honey can effectively inhibit all problematic bacterial pathogens tested
- [P2] gold None, tier None: Q: Can Manuka honey kill every known bacteria?
A: As well as inhibiting planktonic cells, honey can disperse and kill bacteria living in biofilms.
- [P3] gold None, tier None: Q: Can Manuka honey kill every known bacteria?
A: It should be noted that not all Leptospermum species produce active honey, and even within L. scoparium and L. polygalifolium honey MGO levels can range from ∼100 to >1200 ppm
- [P4] gold None, tier None: Q: what conclusions have been found about Manuka honey?
A: Great progress has been made recently in our understanding of therapeutic honey, yet its use in clinical medicine remains limited, even when conventional antibiotics are starting to fail. The complexity in honey, which is arguably its greate
- [P5] gold None, tier None: Q: It seems that Manuka honey is very effective on topical wounds, but is it good at killing bacteria internally?
A: Manuka may inhibit the bacteria that cause a sore (“strep”) throat or gingivitis, but the main components responsible for the antimicrobial activity won’t survive the digestion proces

**Cited:** []  **Error:** None

```
SC1 "Raw manuka honey kills every bacteria scientists have tested it against." -> Supported (0.60; S=0.60 R=0.00): P1 supports (tier 1); P2 not_applicable (tier 1); P3 not_applicable (tier 1) [metric: The passage reports variability in MGO content and notes that not all Leptospermum honey is active. It does not report which bacteria the honey kills.]; P4 not_applicable (tier 2); P5 not_applicable (tier 2) [quantity: The passage mentions only that manuka may inhibit a few specific bacteria. It does not address whether it kills every bacterium tested.]
SC2 "Raw manuka honey kills antibiotic-resistant superbugs." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 1) [condition: The passage does not specifically mention antibiotic-resistant bacteria or superbugs. It refers only to problematic pathogens in general.]; P2 irrelevant (tier 1) [condition: The passage does not mention antibiotic-resistant bacteria, only planktonic and biofilm bacteria.]; P3 irrelevant (tier 1) [metric: The passage does not mention antibiotic-resistant bacteria at all.]; P4 not_applicable (tier 2); P5 irrelevant (tier 2) [condition: The passage does not mention antibiotic-resistant bacteria.]
```

## av-2998  gold=Conflicting  pred=Refuted (0.48)  edge=-

**Claim:** Wuhan is where 5G was rolled out first.

- [P1] gold None, tier None: Q: Was Wuhan one of the first places to get 5G?
A: Wuhan, capital of Hubei, is one of the first pilot cities of the 5G network in China.
- [P2] gold None, tier None: Q: Were there other areas that had the 5G pilot trails in them ?
A: China Mobile, the world’s largest mobile operator in terms of subscribers, had plans to carry out external field test in the cities of Hangzhou, Shanghai, Guangzhou, Suzhou, and Wuhan and deploy more than 100 base stations in these 
- [P3] gold irrelevant, tier None: Q: Where was the first human covid 19 case reported?
A: The first transmission to humans was in Wuhan, China.

**Cited:** ['P2']  **Error:** None

```
SC1 "Wuhan is the place where 5G was rolled out first." -> Refuted (0.48; S=0.00 R=0.48): P1 not_applicable (tier 2); P2 refutes (tier 2); P3 irrelevant (tier 2) [metric: The passage concerns where the first human COVID-19 transmission occurred, not where 5G was first rolled out.]
```

## av-0340  gold=Conflicting  pred=Refuted (0.78)  edge=-

**Claim:** South Africa “has an established vaccine manufacturing capability”

- [P1] gold None, tier None: Q: Is South African president Ramaphosa correct about country’s ability to make vaccines?
A: South Africa has a history of producing human vaccines, though since the early 2000s it has not manufactured vaccines start to finish, largely due to cost.
The country has the expertise to develop vaccines, 
- [P2] gold None, tier None: Q: does the governemt have the capacity to produce vaccines
A: No but  is a public-private entity responsible for the government’s human vaccine procurement. It sources and provides vaccines as part of the government’s expanded programme on immunisation.
- [P3] gold irrelevant, tier None: Q: Has South Africa developed vaccines?
A: But there is only one locally developed human vaccine, The vaccine, developed by a team mostly from UCT, aimed to protect people against a strain of HIV. .

**Cited:** ['P1', 'P2']  **Error:** None

```
SC1 "South Africa has an established vaccine manufacturing capability" -> Refuted (0.78; S=0.00 R=0.78): P1 refutes (tier 1); P2 refutes (tier 3); P3 not_applicable (tier 1) [metric: The passage concerns vaccine development (research origin), not manufacturing capability.]
```

## av-1860  gold=Conflicting  pred=NEE (0.86)  edge=-

**Claim:** Geckos carry pathogenic bacteria in their mouths which are very toxic to humans.

- [P1] gold None, tier None: Q: Are geckos harmful to humans?
A: Wild caught geckos may have different types of bacteria in their oral cavities than captive-hatched ones.

They can, however, carry potentially dangerous bacteria, protozoa or, rarely, a pathogenic fungus that can be transmitted to a human via a bite that puncture
- [P2] gold None, tier None: Q: Are geckos harmful to humans?
A: A dangerous Salmonella outbreak in 16 states has been linked to pet geckos, according to a new report by the U.S. Centers for Disease Control and Prevention.
- [P3] gold None, tier None: Q: Are geckos harmful to humans?
A: There are plenty of myths and superstitions around this creature and many people are scared of these creatures for no good reason. In-fact it is a timid and shy creature which is more scared of you than you are of it. It does not pose any threat to humans.

 H. fr

**Cited:** []  **Error:** None

```
SC1 "Geckos carry pathogenic bacteria in their mouths." -> Supported (0.60; S=0.60 R=0.00): P1 supports (tier 2); P2 not_applicable (tier 2) [metric: The passage links geckos to Salmonella but does not say the bacteria are carried in their mouths.]; P3 not_applicable (tier 4) [metric: The passage addresses whether geckos transmit disease to humans. It does not say whether pathogenic bacteria are present in gecko mouths.]
SC2 "The pathogenic bacteria in geckos' mouths are very toxic to humans." -> NEE (0.86; S=0.00 R=0.14): P1 not_applicable (tier 2) [quantity: The passage calls the bacteria only 'potentially dangerous' if transmitted through a skin-puncturing bite. That falls short of the claim's 'very toxic to humans'.]; P2 not_applicable (tier 2) [entity: The passage concerns Salmonella linked to geckos generally, not bacteria specifically from their mouths, and it calls the outbreak dangerous rather than the bacteria 'very toxic'.]; P3 refutes (tier 4)
```

## av-0500  gold=Conflicting  pred=Supported (0.55)  edge=-

**Claim:** The low-cost steroid dexamethasone is a “life-saving” drug for COVID-19 patients.

- [P1] gold None, tier None: Q: What research has been conducted into the effectiveness of dexamethosone as a COVID-19 treatment?
A: The British Government clinical trial tested six treatment options as part of its RECOVERY trial. One of these was dexamethosone.
- [P2] gold None, tier None: Q: What did the government's RECOVERY trial find out about the effectiveness of dexamethosone as a COVID-19 treatment?
A: Dexamethasone reduced deaths by one-third in ventilated patients (rate ratio 0.65 [95% confidence interval 0.48 to 0.88]; p=0.0003) and by one fifth in other patients receiving o
- [P3] gold None, tier None: Q: What have medical professionals said about the use of dexamethasone against the coronavirus?
A: Department of Health on Wednesday advised the public to be cautious in interpreting the preliminary study findings that steroid drug dexamethasone can reduce the risk of the sickest patients dying from
- [P4] gold None, tier None: Q: When was the claim made?
A: 17/06/2020
- [P5] gold None, tier None: Q: Is there an FDA-approved cure for COVID-19 as of June 17, 2020?
A: No The health official reiterated that there is still no proven cure for and vaccine against COVID-19.

**Cited:** ['P2', 'P3']  **Error:** None

```
SC1 "Dexamethasone saves lives of COVID-19 patients." -> Supported (0.92; S=0.92 R=0.00): P1 not_applicable (tier 1); P2 supports (tier 1); P3 supports (tier 2); P4 irrelevant (tier 4) [other: Passage only gives the claim date and says nothing about dexamethasone's effect on mortality.]; P5 not_applicable (tier 2) [metric: The passage only says there is no proven cure or vaccine. It does not address whether dexamethasone reduces mortality, and a drug can save lives without being a cure.]
SC2 "Dexamethasone is a low-cost steroid." -> Supported (0.55; S=0.55 R=0.00): P1 irrelevant (tier 1) [metric: Passage does not discuss cost.]; P2 supports (tier 1); P3 irrelevant (tier 2) [metric: The passage calls dexamethasone a steroid drug but does not mention its cost.]; P4 irrelevant (tier 4) [other: Passage only gives the claim date and says nothing about dexamethasone's cost.]; P5 irrelevant (tier 2) [other: The passage does not mention cost.]
```

## av-2861  gold=Conflicting  pred=Refuted (0.80)  edge=-

**Claim:** Colon cancer is the third biggest cause of death around the world.

- [P1] gold None, tier None: Q: How common is colon cancer?
A: 1 in 15 men and 1 in 18 women will be diagnosed with bowel cancer during their lifetime, the fourth most common cancer
- [P2] gold None, tier None: Q: Is colon cancer a leading cause of cancer death?
A: Yes it is the second biggest cancer killer.
- [P3] gold None, tier None: Q: Is it a leading cause of death around the world?
A: No It is not among the top 10 global causes of death according the the 2018 WHO report.
- [P4] gold None, tier None: Q: Is it a leading cause of death around the world?
A: Yes For high income countries, colon and rectum cancers is in the top 10 leading causes of death, globally.

**Cited:** ['P3']  **Error:** None

```
SC1 "Colon cancer is the third biggest cause of death around the world." -> Refuted (0.80; S=0.00 R=0.80): P1 not_applicable (tier 3) [metric: The passage ranks bowel cancer by how often it is diagnosed among cancers, not by deaths among all causes. It also appears to refer to the UK rather than the world.]; P2 not_applicable (tier 3) [metric: The passage ranks colon cancer among cancers only ('second biggest cancer killer'), likely for the UK. The claim ranks it among all causes of death worldwide.]; P3 refutes (tier 1); P4 not_applicable (tier 2) [condition: The passage ranks colorectal cancer only for high-income countries, not worldwide. It says only 'top 10', not third, and dates from about 2006.]
```

## av-0024  gold=Conflicting  pred=Supported (0.88)  edge=-

**Claim:** Anxiety levels among young teenagers dropped during the coronavirus pandemic, a study has suggested

- [P1] gold None, tier None: Q: What study is this based on?
A: The study was based on a survey of around 1,000 year 9 students in the south west of England. It found that students reported lower levels of anxiety when surveyed in April and May of this year compared to October 2019. 

It also found an increase in wellbeing but 
- [P2] gold None, tier None: Q: Is this study backed up by further research?
A: There’s nothing wrong with this study in terms of its method or what it claims, but it shouldn’t necessarily be taken to represent the experience of all children across the country. 

It can’t rule out the possibility that the mental toll of the pan
- [P3] gold irrelevant, tier None: Q: Has the study been peer-reviewed and accepted by the scientific community
A: It has not been peer reviewed

**Cited:** ['P1', 'P2']  **Error:** None

```
SC1 "Anxiety levels among young teenagers dropped during the coronavirus pandemic, according to a study." -> Supported (0.88; S=0.88 R=0.00): P1 supports (tier 2); P2 supports (tier 2); P3 irrelevant (tier 1) [metric: The passage only says that some study has not been peer reviewed. It reports nothing about teenage anxiety levels during the pandemic.]
```

## av-1122  gold=NEE  pred=Refuted (0.48)  edge=-

**Claim:** Coronavirus Vaccine has been created in Israel

- [P1] gold None, tier None: Q: What does the World Health Organisation say about the creation of a coronavirus vaccine?
A: Many potential vaccines for COVID-19 are being studied, and several large clinical trials may report results later this year. If a vaccine is proven safe and effective, it must be approved by national regu
- [P2] gold None, tier None: Q: We're the scientists in isreal working towards producing a vaccine
A: Yes In February 27 2020, a post was released saying the scientists were working on a vaccine but no reports has been released to know they were successful
- [P3] gold irrelevant, tier None: Q: What is Covid 19?
A: COVID-19 is a new strain of coronavirus that has not been previously identified in humans.

**Cited:** ['P2']  **Error:** None

```
SC1 "A coronavirus vaccine has been created in Israel." -> Refuted (0.48; S=0.00 R=0.48): P1 not_applicable (tier 1) [entity: The passage covers COVID-19 vaccine development in general. It does not mention Israel or an Israeli vaccine.]; P2 refutes (tier 2); P3 irrelevant (tier 1) [metric: The passage only defines COVID-19 as a new coronavirus strain. It says nothing about vaccine development, in Israel or anywhere else.]
```
