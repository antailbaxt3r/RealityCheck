# Errors: th0.6-tau0.1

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

## av-1043  gold=Refuted  pred=NEE (0.52)  edge=-

**Claim:** Clapping hands  Kills Corona virus

- [P1] gold None, tier None: Q: What is the basis of this claim?
A: Modi declared a Janta curfew on March 22nd (Sunday) where 1.3 billion Indians will have to stay home between 7 am and 9 pm.
“It is a curfew by the public and for the public,” said Modi during his address to the nation on March 19.
He urged the nation that this 
- [P2] gold None, tier None: Q: Does WHO recommend had clapping to prevent/kill Covid-19?
A: No Not mentioned on their advice pages
- [P3] gold irrelevant, tier None: Q: Is Corona virus an "airbourne" Virus?
A: Yes,

**Cited:** []  **Error:** None

```
SC1 "Clapping hands kills the coronavirus." -> NEE (0.52; S=0.00 R=0.48): P1 refutes (tier 2); P2 not_applicable (tier 1) [metric: The passage only says WHO's advice pages do not mention or recommend clapping. It gives no evidence about whether clapping kills the virus.]; P3 irrelevant (tier 1) [metric: The passage addresses whether coronavirus is airborne. It says nothing about clapping hands killing the virus.]
```

## av-0689  gold=Refuted  pred=NEE (0.50)  edge=-

**Claim:** In the UK 118,000 care home residents had been tested for Covid-19 as of mid-May 2020

- [P1] gold None, tier None: Q: Where did 118, 000 as a number of tested individuals come from
A: It represents the number of tests that were registered and the number of individuals that were actually tested
- [P2] gold None, tier None: Q: What is the number of care home residents that have been tested for the virus
A: Residents in care homes	tested is 100,900
- [P3] gold irrelevant, tier None: Q: what was the global death toll for Covid 19 by mid 2020?
A: By April 11 2020 global death toll had reached 100.000

**Cited:** []  **Error:** None

```
SC1 "In the UK, 118,000 care home residents had been tested for Covid-19 as of mid-May 2020." -> NEE (0.50; S=0.50 R=0.00): P1 supports (tier 1, numbers match); P2 not_applicable (tier 1, numbers contradicts) [time: The passage reports a figure from statistics to 8 July 2020, not as of mid-May 2020. It may also cover only a specific testing route or region rather than all UK testing.]; P3 irrelevant (tier 2, numbers contradicts) [entity: The passage reports the global Covid-19 death toll in April 2020. It says nothing about testing of UK care home residents.]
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

## av-2875  gold=Conflicting  pred=NEE (0.66)  edge=-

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
SC2 "Raw manuka honey kills antibiotic-resistant superbugs." -> NEE (0.66; S=0.00 R=0.00): P1 not_applicable (tier 1) [condition: The passage does not specifically mention antibiotic-resistant bacteria or superbugs. It refers only to problematic pathogens in general.]; P2 irrelevant (tier 1) [condition: The passage does not mention antibiotic-resistant bacteria, only planktonic and biofilm bacteria.]; P3 irrelevant (tier 1) [metric: The passage does not mention antibiotic-resistant bacteria at all.]; P4 not_applicable (tier 2); P5 irrelevant (tier 2) [condition: The passage does not mention antibiotic-resistant bacteria.]
```

## av-2998  gold=Conflicting  pred=NEE (0.52)  edge=-

**Claim:** Wuhan is where 5G was rolled out first.

- [P1] gold None, tier None: Q: Was Wuhan one of the first places to get 5G?
A: Wuhan, capital of Hubei, is one of the first pilot cities of the 5G network in China.
- [P2] gold None, tier None: Q: Were there other areas that had the 5G pilot trails in them ?
A: China Mobile, the world’s largest mobile operator in terms of subscribers, had plans to carry out external field test in the cities of Hangzhou, Shanghai, Guangzhou, Suzhou, and Wuhan and deploy more than 100 base stations in these 
- [P3] gold irrelevant, tier None: Q: Where was the first human covid 19 case reported?
A: The first transmission to humans was in Wuhan, China.

**Cited:** []  **Error:** None

```
SC1 "Wuhan is the place where 5G was rolled out first." -> NEE (0.52; S=0.00 R=0.48): P1 not_applicable (tier 2); P2 refutes (tier 2); P3 irrelevant (tier 2) [metric: The passage concerns where the first human COVID-19 transmission occurred, not where 5G was first rolled out.]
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

## av-0500  gold=Conflicting  pred=NEE (0.45)  edge=-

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

**Cited:** []  **Error:** None

```
SC1 "Dexamethasone saves lives of COVID-19 patients." -> Supported (0.92; S=0.92 R=0.00): P1 not_applicable (tier 1); P2 supports (tier 1); P3 supports (tier 2); P4 irrelevant (tier 4) [other: Passage only gives the claim date and says nothing about dexamethasone's effect on mortality.]; P5 not_applicable (tier 2) [metric: The passage only says there is no proven cure or vaccine. It does not address whether dexamethasone reduces mortality, and a drug can save lives without being a cure.]
SC2 "Dexamethasone is a low-cost steroid." -> NEE (0.45; S=0.55 R=0.00): P1 irrelevant (tier 1) [metric: Passage does not discuss cost.]; P2 supports (tier 1); P3 irrelevant (tier 2) [metric: The passage calls dexamethasone a steroid drug but does not mention its cost.]; P4 irrelevant (tier 4) [other: Passage only gives the claim date and says nothing about dexamethasone's cost.]; P5 irrelevant (tier 2) [other: The passage does not mention cost.]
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

## av-3094  gold=NEE  pred=Refuted (0.60)  edge=-

**Claim:** Ivermectin is a treatment for coronavirus.

- [P1] gold None, tier None: Q: What is ivermectin?
A: Ivermectin is one of the most important antibiotics discovered.
- [P2] gold None, tier None: Q: Could invermectin be used as a treatment for Covid-19?
A: The clinical efficacy and utility of ivermectin in SARS CoV-2 infected patients are unpredictable at this stage, as we are dealing with a completely novel virus. We await results of well-designed large scale randomized controlled clinical 
- [P3] gold irrelevant, tier None: Q: What Is COVID-19?
A: COVID-19 is a new strain of coronavirus

**Cited:** ['P2']  **Error:** None

```
SC1 "Ivermectin is a treatment for coronavirus." -> Refuted (0.60; S=0.00 R=0.60): P1 irrelevant (tier 1) [metric: The passage only describes ivermectin as an important drug. It says nothing about its efficacy against coronavirus.]; P2 not_applicable (tier 1); P3 irrelevant (tier 1) [other: The passage only defines COVID-19 as a new coronavirus strain. It says nothing about ivermectin or any treatment.]; P2 refutes (tier 1)
```

## av-0821  gold=NEE  pred=Refuted (0.64)  edge=-

**Claim:** Probability of Coronavirus could reduce from 70% to 1.5% if the COVID-19 carrier and a healthy person are both wearing masks.

- [P1] gold None, tier None: Q: When should one wear a mask
A: “In the light of evolving evidence, the World Health Organization advises governments to encourage the general public to wear masks where there is widespread Covid-19 transmission and physical distancing is difficult, such as on public transport, in shops or in othe
- [P2] gold None, tier None: Q: Is there any data that gives a percentage figure for the efficacy of masks?
A: “CDC can’t confirm the accuracy of the numbers reflected in this image. Currently we are not finding any data that can quantify risk reduction from the use of masks”, a CDC spokesperson told Reuters.
- [P3] gold None, tier None: Q: Is there any data that gives a percentage figure for the efficacy of masks?
A: Overall, the evidence suggests there may be a small benefit to wearing some kind of face covering. They do seem to prevent sick people from spreading the virus, but the evidence is weak and inconsistent, says Hunter.

**Cited:** ['P2']  **Error:** None

```
SC1 "The probability of coronavirus transmission could fall from 70% to 1.5% if both the COVID-19 carrier and the healthy person wear masks." -> Refuted (0.64; S=0.00 R=0.64): P1 not_applicable (tier 2) [metric: The passage gives WHO guidance on when to wear masks. It gives no transmission probabilities or any figures like 70% versus 1.5%.]; P2 not_applicable (tier 2); P3 not_applicable (tier 2); P2 refutes (tier 2)
```

## av-1150  gold=Supported  pred=NEE (0.83)  edge=-

**Claim:** There have been no deaths from the novel coronavirus in South Africa (as of March 12, 2020)

- [P1] gold None, tier None: Q: were there any death in the province as of march 12th
A: No there was no death and even the news of a family of 3 dying because of the virus was fake
- [P2] gold None, tier None: Q: How many cases of Covid 19 had South Africa reported by March 12 2020?
A: A total of 17 positive covid  cases as of March 12.
- [P3] gold None, tier None: Q: When was South Africa's first confirmed covid death?
A: The first death from the disease was reported on 27 March 2020.

**Cited:** []  **Error:** None

```
SC1 "There have been no deaths from the novel coronavirus in South Africa as of March 12, 2020." -> NEE (0.83; S=0.17 R=0.00): P1 not_applicable (tier 4) [entity: The passage reports no deaths in an unspecified 'province', not South Africa as a whole. It is not even clear the province is in South Africa.]; P2 not_applicable (tier 4) [metric: The passage reports confirmed case counts, not deaths, so it neither confirms nor rules out deaths.]; P3 supports (tier 4)
```

## av-1071  gold=Supported  pred=NEE (0.44)  edge=-

**Claim:** China has closed down its last makeshift coronavirus hospital in Wuhan as there is not enough new cases to support them.

- [P1] gold None, tier None: Q: How many corona virus hospitals are open in Wuhan, China?
A: the last two of 16 makeshift hospitals that had been set up in Wuhan to combat the new coronavirus outbreak were closed on 10th March 2020.
- [P2] gold None, tier None: Q: Did China has closed down its last coronavirus hospital as there were  not enough new cases to support them ?
A: Correct. On 10 March 2020, the last two of 16 makeshift hospitals that had been set up in Wuhan to combat the new coronavirus outbreak were closed. On 18 March 2020, no new Covid-19 ca
- [P3] gold irrelevant, tier None: Q: Did China  close down coronavirus hospital as there were not enough new cases ?
A: Correct. On 10 March 2020, the last two of 16 makeshift hospitals that had been set up in Wuhan to combat the new coronavirus outbreak were closed, according to local news sources and international media. On 18 Mar

**Cited:** []  **Error:** None

```
SC1 "China has closed down its last makeshift coronavirus hospital in Wuhan." -> Supported (0.74; S=0.74 R=0.00): P1 supports (tier 2); P2 supports (tier 2); P3 supports (tier 2)
SC2 "The makeshift coronavirus hospitals in Wuhan were closed because there were not enough new cases to support them." -> NEE (0.44; S=0.56 R=0.00): P1 not_applicable (tier 2) [metric: The passage reports the closures but gives no reason for them, such as a lack of new cases.]; P2 supports (tier 2); P3 supports (tier 2)
```

## av-1238  gold=Supported  pred=NEE (0.52)  edge=-

**Claim:** A doctor's office in New South Wales was visited by people who had been exposed to the coronavirus.

- [P1] gold None, tier None: Q: Did new south wales endure a coronavirus outbreak in 2020?
A: Three cases of coronavirus confirmed in NSW in nan 2020
- [P2] gold None, tier None: Q: Did any people with coronavirus visit their doctor?
A: They contacted their GP, they called ahead and were double-masked when they presented to the GP clinic.
- [P3] gold None, tier None: Q: Did a doctor in Wales have Covid-19 patients in his office
A: Three adult males have been diagnosed with the novel coronavirus. Two cases had travelled to Wuhan, China and one case had direct contact with a confirmed case from Wuhan while in China.

**Cited:** []  **Error:** None

```
SC1 "A doctor's office in New South Wales was visited by people who had been exposed to the coronavirus." -> NEE (0.52; S=0.48 R=0.00): P1 not_applicable (tier 2) [metric: The passage reports confirmed coronavirus cases in NSW, not a doctor's office being visited by exposed people.]; P2 supports (tier 2); P3 not_applicable (tier 1) [metric: The passage reports confirmed coronavirus diagnoses in NSW, not whether exposed people visited a doctor's office.]
```

## av-0231  gold=Supported  pred=NEE (0.71)  edge=-

**Claim:** US healthcare workers still don't have enough PPE during the COVID-19 pandemic

- [P1] gold None, tier None: Q: What is PPE to a health care worker?
A: Personal Protective Equipment is typically used in healthcare and lab settings, worn by workers to block infection by viruses and bacteria from bodily fluids.
- [P2] gold None, tier None: Q: Is PPE regulated?
A: PPE is regulated by the FDA to ensure it is resistant to rips/tears and effectively blocks fluids.
- [P3] gold None, tier None: Q: Which Health care workers must wear PPE?
A: Healthcare workers directly caring for people with COVID-19 must wear full PPE,
- [P4] gold None, tier None: Q: What does PPE consist of?
A: PPE items include gowns/clothing, gloves, face shields or goggles, surgical masks and/or respirator masks.
- [P5] gold None, tier None: Q: Did health care workers report a shortage of ppe in the U.S during the covid pandemic?
A: (NNU’s) second COVID-19 survey of U.S. nurses showed 87% of nurses who work at hospitals reported reusing at least one
piece of single-use PPE. Reusing single-use PPE is a dangerous
practice that can increas

**Cited:** []  **Error:** None

```
SC1 "US healthcare workers still do not have enough personal protective equipment (PPE) during the COVID-19 pandemic." -> NEE (0.71; S=0.29 R=0.00): P1 irrelevant (tier 4) [metric: The passage only defines PPE. It says nothing about whether US healthcare workers have enough of it during COVID-19.]; P2 irrelevant (tier 3) [metric: The passage covers FDA regulation of PPE, not whether US healthcare workers have enough PPE supply.]; P3 not_applicable (tier 3) [metric: The passage says which workers must wear PPE. It says nothing about whether the PPE supply is sufficient, and it dates from March 2020.]; P4 irrelevant (tier 3) [metric: The passage only defines which items count as PPE. It says nothing about whether US healthcare workers have enough PPE.]; P5 supports (tier 3)
```

## av-2860  gold=Supported  pred=Conflicting (0.60)  edge=-

**Claim:** Around 8 crore of India's children have been given the Measles Rubella (MR) vaccination, which was launched in India in February 2017.

- [P1] gold None, tier None: Q: When was the Measles Rubella (MR) vaccination, launched in India?
A: from August 2017 with the aim to eliminate measles and control rubella/congenital rubella syndrome (CRS) by 2020.
- [P2] gold None, tier None: Q: When was the claim about administered vaccine doses made?
A: 01/05/2018
- [P3] gold None, tier None: Q: How many doses of the vaccine in the claim had been given by 2018?
A: The Measles-Rubella campaign started from February 2017 and has been rolled out in 21 states/UTs by July, 2018, covering nearly 9.2 crore children
- [P4] gold None, tier None: Q: How many doses of the Measles-Rubella vaccine # had been given by 2018?
A: nearly 9.2 crore (More than mentioned in the claim but the claim does say "Around"

**Cited:** ['P1', 'P3']  **Error:** None

```
SC1 "Around 8 crore of India's children have been given the Measles Rubella (MR) vaccination." -> Supported (0.60; S=0.60 R=0.00): P1 not_applicable (tier 1) [metric: The passage gives only the launch timing and goals, not the number of children vaccinated.]; P2 irrelevant (tier 4) [other: The passage only gives the date the claim was made. It reports no vaccination figures.]; P3 not_applicable (tier 1, numbers match) [time: The passage reports coverage as of July 2018, not as of May 2018. A figure of 9.2 crore by July fits with about 8 crore a few months earlier, but it does not directly confirm the May figure.]; P4 supports (tier 1, numbers match)
SC2 "The Measles Rubella (MR) vaccination was launched in India in February 2017." -> Conflicting (0.60; S=0.92 R=0.60): P1 refutes (tier 1); P2 irrelevant (tier 4) [other: The passage does not mention the MR vaccination launch date.]; P3 supports (tier 1); P4 irrelevant (tier 1) [metric: The passage gives no launch date for the MR vaccination campaign.]
```

## av-3414  gold=Supported  pred=NEE (0.91)  edge=-

**Claim:** US state of Georgia has “almost 100,000 more COVID-19 cases, almost twice as many deaths and almost 600 more nursing home deaths than North Carolina, US.

- [P1] gold None, tier None: Q: What date was the debate where the claim was made?
A: The claim was made on 14/10/2020.
- [P2] gold None, tier None: Q: How many deaths from COVID-19 were recorded in Georgia on 14/10/2020?
A: Georgia’s health department reported 7,470 total deaths from COVID-19.
- [P3] gold None, tier None: Q: How many deaths from COVID-19 were recorded in North Carolina on 14/10/2020?
A: On 14/10/2020 North Carolina’s health department reported 3,856 total deaths from COVID-19.
- [P4] gold None, tier None: Q: How many COVID-19 cases were recorded in North Carolina on 14/10/2020?
A: North Carolina’s health department reported 236,407 confirmed COVID-19 cases.
- [P5] gold None, tier None: Q: How many COVID-19 cases were recorded in Georgia on 14/10/2020?
A: Georgia’s health department reported 334,601 COVID-19 cases.

**Cited:** []  **Error:** None

```
SC1 "Georgia has almost 100,000 more COVID-19 cases than North Carolina." -> Supported (0.85; S=0.85 R=0.00): P1 irrelevant (tier 2) [other: The passage gives only the debate date and reports no COVID-19 case figures.]; P2 irrelevant (tier 1) [metric: The passage reports only Georgia deaths. It gives no case counts and no North Carolina comparison.]; P3 irrelevant (tier 1) [metric: The passage reports only North Carolina deaths, not case counts for either state.]; P4 not_applicable (tier 1) [entity: The passage gives only North Carolina's case count, dated a month after the claim, with no Georgia figure, so the difference cannot be assessed.]; P5 not_applicable (tier 1) [comparator: The passage gives only Georgia's case total, with no North Carolina comparison, and it is dated a month after the claim.]; P1 supports (tier 1)
SC2 "Georgia has almost twice as many COVID-19 deaths as North Carolina." -> Supported (0.85; S=0.85 R=0.00): P1 irrelevant (tier 2) [other: The passage gives only the debate date and reports no COVID-19 death figures.]; P2 not_applicable (tier 1) [comparator: The passage gives Georgia's death total only, with no North Carolina figure to compare against. It is also dated a month after the claim.]; P3 not_applicable (tier 1) [time: The passage gives North Carolina's death total for 14 Oct 2020, a month after the claim date, and gives no Georgia figure for comparison.]; P4 irrelevant (tier 1) [metric: The passage reports no death figures for either state.]; P5 irrelevant (tier 1) [metric: The passage gives no death figures.]; P1 supports (tier 1)
SC3 "Georgia has almost 600 more COVID-19 nursing home deaths than North Carolina." -> NEE (0.91; S=0.00 R=0.00): P1 irrelevant (tier 2) [other: The passage gives only the debate date and reports no nursing home death figures.]; P2 irrelevant (tier 1) [metric: The passage has no nursing home death data and no North Carolina comparison.]; P3 irrelevant (tier 1) [metric: The passage does not mention nursing home deaths.]; P4 irrelevant (tier 1) [metric: The passage reports no nursing home death figures.]; P5 irrelevant (tier 1) [metric: The passage gives no nursing home death figures.]
```

## av-0833  gold=Supported  pred=NEE (0.82)  edge=-

**Claim:** No Covid-19 patients in the United States have been denied a ventilator.

- [P1] gold None, tier None: Q: Was there a ventilator shortage in the USA for covid-19 patients?
A: On April 6, Cuomo said his state had not "lost anyone because we didn't have a bed or we didn't have a ventilator.".
- [P2] gold None, tier None: Q: How many ventilators were available vs people admitted with Covid-19?
A: Around 50% of total ventilators ended up being in use.
- [P3] gold irrelevant, tier None: Q: How many deaths has there been from Covid-19 in United States?
A: 572,200

**Cited:** []  **Error:** None

```
SC1 "No Covid-19 patients in the United States have been denied a ventilator." -> NEE (0.82; S=0.00 R=0.00): P1 not_applicable (tier 4) [entity: The passage covers only New York state (per Cuomo), not the whole United States, and dates from April 6, not April 21. It also concerns deaths from a lack of ventilators, not denial of ventilators.]; P2 not_applicable (tier 1) [entity: The passage covers ventilator utilization in New Jersey, not whether any Covid-19 patients nationwide were denied a ventilator.]; P3 irrelevant (tier 4) [metric: The passage reports a total death count, not whether any patients were denied ventilators. It is also undated, and the figure suggests a much later period than the claim date.]
```

## av-1057  gold=Supported  pred=NEE (0.83)  edge=-

**Claim:** The World Health Organization's director-general, Tedros Adhanom Ghebreyesus, overstated the COVID-19 fatality rate.

- [P1] gold None, tier None: Q: Is the COVID-19 fatality rate in 2020 overstated by Tedros Adhanom Ghebreyesus ?
A: The fatality rate of the coronavirus was based on current data available of known positive cases and known deaths.
Oftentimes estimates have to be made because data is just not yet available. The Director General 
- [P2] gold None, tier None: Q: What is the COVID-19 fatality rate in 2020 ?
A: Healthcare
Visualizing the History of Pandemics

Published 3 years ago

on March 14, 2020

By Nicholas LePan
Graphics/Design:

    Harrison Schell

Tweet
Share
Share
Reddit
Email

The History of Pandemics

Pan·dem·ic /panˈdemik/ (of a disease) preva
- [P3] gold irrelevant, tier None: Q: Is gargling warm water with salt or vinegar listed as an effective treatment for COVID-19 by the World Health Organization (WHO)?
A: No No, gargling warm water with salt or vinegar is not listed as an effective treatment for COVID-19 by the World Health Organization (WHO).

**Cited:** []  **Error:** None

```
SC1 "The World Health Organization's director-general, Tedros Adhanom Ghebreyesus, overstated the COVID-19 fatality rate." -> NEE (0.83; S=0.17 R=0.00): P1 supports (tier 4); P2 irrelevant (tier 2) [entity: The passage lists historical pandemic death tolls and does not mention Tedros or any fatality rate he stated.]; P3 irrelevant (tier 1) [metric: The passage is about whether gargling salt water or vinegar treats COVID-19. It says nothing about Tedros's statements on the fatality rate.]
```

## av-1822  gold=Supported  pred=NEE (0.45)  edge=-

**Claim:** The UK has lost its measles free status just three years after the virus was eliminated.

- [P1] gold None, tier None: Q: Did the WHO ever announce that the UK had eliminated the measles virus
A: The WHO listed the UK among 42 other countries that had eliminated the virus s of 2016
- [P2] gold None, tier None: Q: Does "eliminated" mean that there were no cases of the measles virus in the year it was declared
A: WHO defines measles elimination as the absence of circulating measles, in the presence of high vaccine coverage, along with good systems to identify cases of the disease. In countries that have eli
- [P3] gold None, tier None: Q: Has the WHO removed the UK from the list of countries that were measles free
A: In 2019, WHO determined that the UK could no longer be consider as ‘eliminated’ and that transmission of measles had been re-established.

**Cited:** []  **Error:** None

```
SC1 "The UK has lost its measles-free status." -> Supported (0.92; S=0.92 R=0.00): P1 not_applicable (tier 1) [time: Passage reports elimination status as of 2016, not loss of status as of 2019.]; P2 not_applicable (tier 1) [metric: The passage only gives WHO's definition of measles elimination. It does not say whether the UK lost its status.]; P3 supports (tier 1)
SC2 "The UK lost its measles-free status three years after measles was eliminated in the UK." -> NEE (0.45; S=0.55 R=0.00): P1 supports (tier 1); P2 not_applicable (tier 1) [metric: The passage defines elimination but gives no timeline for when the UK achieved or lost the status.]; P3 not_applicable (tier 1) [other: The passage confirms the 2019 loss of status but does not say when measles was originally eliminated, so it gives no interval to check against 'three years'.]
```

## av-1451  gold=Supported  pred=NEE (0.56)  edge=-

**Claim:** Over the past two years, climate and weather disaster damage has cost the U.S. over $400 billion.

- [P1] gold None, tier None: Q: What was the  cost of climate damage to the U.S in 2017?
A: 2017 was the costliest year on record for natural disasters in the United States, with a price tag of at least $306 billion.
- [P2] gold None, tier None: Q: What was the  cost of climate damage to the U.S in 2018?
A: wildfires push 2018 disaster costs to $91 billion
- [P3] gold irrelevant, tier None: Q: Has there been any testing of 5G on humans?
A: Yes There has been research on exposure to radio frequencies over the years.

**Cited:** []  **Error:** None

```
SC1 "Over the past two years, climate and weather disaster damage has cost the U.S. over $400 billion." -> NEE (0.56; S=0.44 R=0.00): P1 not_applicable (tier 2, numbers contradicts) [time: The passage gives the cost for 2017 only. The claim covers the two years before December 2019 (roughly 2018–2019).]; P2 not_applicable (tier 2, numbers contradicts) [time: The passage gives costs only for 2018, a single year, not the two-year total the claim describes.]; P3 irrelevant (tier 1) [other: The passage is about 5G and radio-frequency exposure research. It says nothing about the cost of U.S. climate or weather disasters.]; P1 supports (tier 2)
```

## av-3248  gold=Refuted  pred=NEE (0.45)  edge=-

**Claim:** Dr. Ebeneezer, a medical doctor and a herbal practitioner at the Amuzu Hospital has instructed men to have sex at least 21 times a month to avoid prostate cancer.

- [P1] gold None, tier None: Q: Who is Dr Ebeneezer?
A: The original article claims Ebeneezer is a medical doctor and a herbal practitioner at the Amuzu Hospital
- [P2] gold None, tier None: Q: Is amount of sex or ejaculation linked to prostate cancer?
A: Yes Evidence suggests that ejaculation frequency may be inversely related to the risk of prostate cancer (PCa), a disease for which few modifiable risk factors have been identified.
- [P3] gold None, tier None: Q: Did the study conclude or recommend that men have sex/ejaculate 21 times per month?
A: No That was not their conclusion, only that more frequent ejaculation is associated with lower risk of prostate cancer.

**Cited:** []  **Error:** None

```
SC1 "Dr. Ebeneezer, a medical doctor and herbal practitioner at the Amuzu Hospital, has instructed men to have sex at least 21 times a month to avoid prostate cancer." -> NEE (0.88; S=0.12 R=0.00): P1 supports (tier 4, numbers match); P2 irrelevant (tier 1) [entity: The passage does not mention Dr. Ebeneezer, the Amuzu Hospital, or any instruction given to men.]; P3 irrelevant (tier 1) [entity: The passage concerns a study's conclusions, not Dr. Ebeneezer's statements.]
SC2 "Men having sex at least 21 times a month avoids prostate cancer." -> NEE (0.45; S=0.50 R=0.55): P1 not_applicable (tier 4) [other: The passage only says who Dr. Ebeneezer is. It gives no evidence that this sexual frequency prevents prostate cancer.]; P2 supports (tier 1); P3 refutes (tier 1)
```

## av-2517  gold=Refuted  pred=NEE (0.42)  edge=-

**Claim:** Cancer is Candida or Fungus.

- [P1] gold None, tier None: Q: What is cancer
A: Cancer is when abnormal cells divide in an uncontrolled way
- [P2] gold None, tier None: Q: How does cancer start
A: Most cancers start due to gene changes that happen over a person’s lifetime. 
Sometimes cancers start due to inherited faulty genes passed down in families but this is rare.
- [P3] gold irrelevant, tier None: Q: What is the total number of cancer cases in Nigeria in 2020?
A: Total: 233 911

**Cited:** []  **Error:** None

```
SC1 "Cancer is Candida or a fungus." -> NEE (0.42; S=0.00 R=0.58): P1 refutes (tier 2); P2 refutes (tier 2); P3 irrelevant (tier 1) [metric: The passage reports cancer incidence counts in Nigeria. It says nothing about what cancer is or whether it is a fungal or Candida infection.]
```

## av-2419  gold=Refuted  pred=NEE (0.74)  edge=-

**Claim:** In 2018, US drug prices  declined for the first time in 46 years.

- [P1] gold None, tier None: Q: How much did the prescription drug consumer price index for February 2018 rise?
A: 0.4
- [P2] gold None, tier None: Q: How much did the prescription drug consumer price index for February 2018 rise?
A: 0.1
- [P3] gold None, tier None: Q: How much did the prescription drug consumer price index for February 2017 rise?
A: 0.6
- [P4] gold None, tier None: Q: How much did the prescription drug consumer price index for February 2017 rise?
A: 0.4
- [P5] gold None, tier None: Q: Were there price hikes in brand-name prescription drug prices in 2018?
A: Yes For the first seven months of 2018, there were 96 price hikes for every price cut.

**Cited:** []  **Error:** None

```
SC1 "In 2018, US drug prices declined for the first time in 46 years." -> NEE (0.74; S=0.00 R=0.00): P1 not_applicable (tier 1) [time: The passage reports a single month's change (February 2018), not the full-year 2018 change or a 46-year comparison.]; P2 not_applicable (tier 1) [time: The passage gives a single-month (February 2018) change, while the claim is about the full-year 2018 change compared with the prior 46 years.]; P3 not_applicable (tier 1) [time: The passage reports a single monthly CPI change for February 2017, not the annual 2018 change or the 46-year comparison.]; P4 not_applicable (tier 1) [time: The passage reports a single monthly CPI change for February 2017, not the full-year change for 2018 or the 46-year history.]; P5 not_applicable (tier 2) [entity: The passage covers only brand-name drugs and counts list-price hikes versus cuts. The claim concerns overall US drug price change, such as an aggregate price index.]
```

## av-1130  gold=Refuted  pred=NEE (0.83)  edge=-

**Claim:** Drinking water regularly will kill COVID-19.

- [P1] gold None, tier None: Q: Does Drinking water prevent covid-19 infection?
A: No While staying hydrated by drinking water is important for overall health, it does not prevent coronavirus infection.
- [P2] gold None, tier None: Q: Where can Covid-19 enter and infect the human body?
A: eyes, nose or mouth. From there, the virus can enter your body and infect you.
- [P3] gold None, tier None: Q: Can Covid-19 infect a person only through the mouth?
A: No No can enter through eyes, nose and mouth.

**Cited:** []  **Error:** None

```
SC1 "Drinking water regularly kills COVID-19." -> NEE (0.83; S=0.00 R=0.17): P1 refutes (tier 4); P2 irrelevant (tier 1) [metric: The passage covers how the virus enters the body (eyes, nose, mouth). It says nothing about drinking water killing the virus.]; P3 irrelevant (tier 1) [metric: The passage covers how COVID-19 enters the body, not whether drinking water kills the virus.]
```

## av-3487  gold=Refuted  pred=NEE (0.56)  edge=-

**Claim:** The U.S. Centers for Disease Control and Prevention fraudulently add deaths from poisoning, trauma, and unintentional injury to their tally of COVID-19 deaths.

- [P1] gold None, tier None: Q: Did other illnesses show on death certificates of people who had died with / of Covid?
A: Yes There are lots of rules for how and when to add different illnesses onto death certificates, depending on whether the patient died of or with something, and whether this comorbidity exacerbated, in this 
- [P2] gold None, tier None: Q: Is it clear in the process of  documenting a death whether Covid was a likely cause of death or a comorbidity?
A: “When the evidence tells you that COVID-19 was the likely cause of death then you should report it as the likely cause of death, whether you have a lab test or not. And medical examin
- [P3] gold None, tier None: Q: Have Covid deaths statistics been inflated?
A: "I don’t think in any case are we over-estimating the deaths due to COVID-19. I think most likely we’re underestimating and in some cases we may be underestimating by a lot"

**Cited:** []  **Error:** None

```
SC1 "The U.S. CDC fraudulently adds deaths from poisoning to its tally of COVID-19 deaths." -> NEE (0.56; S=0.00 R=0.44): P1 not_applicable (tier 1) [metric: The passage covers comorbid illnesses listed on death certificates. It does not address the CDC adding poisoning deaths to the COVID-19 tally, or any fraud.]; P2 not_applicable (tier 2) [other: The passage discusses general death-certification practice. It does not address the inclusion of poisoning deaths in the CDC's COVID-19 tally.]; P3 refutes (tier 2)
SC2 "The U.S. CDC fraudulently adds deaths from trauma to its tally of COVID-19 deaths." -> NEE (0.56; S=0.00 R=0.44): P1 not_applicable (tier 1) [metric: The passage covers comorbid illnesses on death certificates, not trauma deaths being counted in the COVID-19 tally.]; P2 not_applicable (tier 2) [other: The passage discusses general death-certification practice. It does not address the inclusion of trauma deaths in the tally.]; P3 refutes (tier 2)
SC3 "The U.S. CDC fraudulently adds deaths from unintentional injury to its tally of COVID-19 deaths." -> NEE (0.56; S=0.00 R=0.44): P1 not_applicable (tier 1) [metric: The passage covers comorbid illnesses on death certificates, not unintentional injury deaths being counted in the COVID-19 tally.]; P2 not_applicable (tier 2) [other: The passage discusses general death-certification practice. It does not address the inclusion of unintentional injury deaths in the tally.]; P3 refutes (tier 2)
```

## av-1074  gold=Refuted  pred=NEE (0.86)  edge=-

**Claim:** A charitable hospital in Pakistan charged patients for novel coronavirus tests

- [P1] gold None, tier None: Q: Which hospital is alleged to have done this?
A: Shaukat Khanum Memorial Cancer Hospital and Research Centre
- [P2] gold None, tier None: Q: Did the Shaukat Khanum Memorial Cancer Hospital and Research Centre charge people for free tests?
A: No They have denied the claims.
- [P3] gold irrelevant, tier None: Q: When did Richard A Rothschild file a patent for novel coronavirus tests?
A: May 2020

**Cited:** []  **Error:** None

```
SC1 "A charitable hospital in Pakistan charged patients for novel coronavirus tests" -> NEE (0.86; S=0.00 R=0.14): P1 not_applicable (tier 4); P2 refutes (tier 4); P3 irrelevant (tier 1) [entity: The passage is about a patent filing by an individual, not a Pakistani charitable hospital charging patients.]
```

## av-0946  gold=Refuted  pred=NEE (0.66)  edge=-

**Claim:** Data from a Philippine General Hospital claims that there is a correlation between grocery shopping and COVID-19

- [P1] gold None, tier None: Q: Can grocery shopping increase transmission of COVID-19?
A: Yes The US Centers for Disease Control and Prevention (CDC) states in a fact sheet: “The virus is thought to spread mainly from person-to-person… It may be possible that a person can get COVID-19 by touching a surface or object that has t
- [P2] gold None, tier None: Q: Did the Philippine General Hospital claim that there is a correlation between grocery shopping and COVID-19?
A: No In a statement posted on Facebook on April 4, 2020, the hospital said: “There is no such observed trend with our admitted COVID-19 (+) patients acquiring the illness from groceries.
- [P3] gold None, tier None: Q: What did the Philippine General Hospital say about this claim
A: They said that there was no such correlation between their COVID-19 patients and grocery shopping

**Cited:** []  **Error:** None

```
SC1 "Data from a Philippine General Hospital shows a correlation between grocery shopping and COVID-19." -> NEE (0.66; S=0.00 R=0.34): P1 not_applicable (tier 1) [condition: The passage cites general CDC guidance on how the virus spreads. It says nothing about data from a Philippine General Hospital showing a correlation.]; P2 refutes (tier 4); P3 refutes (tier 4)
```

## av-0471  gold=Refuted  pred=NEE (0.44)  edge=-

**Claim:** Vijaya Hospital founder's son died of Covid-19

- [P1] gold None, tier None: Q: Who runs the Vijaya hospital?
A: Vijaya Hospital Group runs Vijaya Hospital and Vijaya Health Centre at Vadapalani in Chennai. The group is founded by B. Nagi Reddy, publisher of children’s magazine ‘Chandamama’, founder of Vijaya Vauhini Studios. One of Nagi Reddy’s sons, Viswanatha Reddy is the
- [P2] gold None, tier None: Q: Who is the person who died?
A: Sarath Reddy, son of B. Viswanatha Reddy and grandson of B. Nagi Reddy
- [P3] gold None, tier None: Q: How did he die?
A: B. Sarath Reddy died of Coronavirus on June 19. Jeeva said that Sarath Reddy was infected by the virus a few days ago and put on a ventilator at Vijaya Health Centre before he breathed his last.
- [P4] gold None, tier None: Q: Does B. Viswanatha Reddy work at B. Nagi Reddy Hospital?
A: Yes B. Viswanatha Reddy is the Chief Administrative Officer.

**Cited:** []  **Error:** None

```
SC1 "The son of Vijaya Hospital's founder died of Covid-19." -> NEE (0.44; S=0.56 R=0.00): P1 not_applicable (tier 3) [metric: The passage identifies the founder's son and his role at the hospital, but it says nothing about any death or about Covid-19.]; P2 not_applicable (tier 2, numbers match) [entity: The passage describes the deceased as the grandson of producer B. Nagi Reddy and never mentions Vijaya Hospital or its founder, so it cannot confirm the deceased was the founder's son.]; P3 supports (tier 2); P4 irrelevant (tier 3) [metric: The passage only states B. Viswanatha Reddy's job title. It says nothing about any death or about Covid-19, and it does not establish that he is the founder's son.]
```

## av-0669  gold=Conflicting  pred=NEE (0.86)  edge=-

**Claim:** The Influenza, MMRV, Varicella, Rotavirus and Zoster vaccines  contain potassium chloride,

- [P1] gold None, tier None: Q: What is Potassium Chloride?
A: Potassium chloride (KCl, CAS Reg. No. 7447-40-7) is a white, odorless solid prepared from source minerals by fractional crystallization or flotation. It is soluble in water and glycerol and has a saline taste at low concentration levels.
- [P2] gold None, tier None: Q: How is Potassium Chloride used by humans?
A: Potassium is a mineral that is needed for several functions of your body, especially the beating of your heart.

Potassium chloride is used to prevent or to treat low blood levels of potassium (hypokalemia). Potassium levels can be low as a result of a
- [P3] gold None, tier None: Q: Is Potassium Chloride included in the list of ingredients for MMR vaccine?
A: No Active ingredients: Weakened forms of the live viruses that cause measles, mumps, and rubella.

Inactive ingredients: Sorbitol (14.5mg), sodium phosphate, potassium phophosphate, sucrose (1.9 mg), sodium chloride, hy
- [P4] gold None, tier None: Q: Is Potassium Chloride included in the list of ingredients for zoster vaccine?
A: Yes Active Ingredient: a weakened form of the varicella-zoster virus.

Inactive Ingredients: sucrose, hydrolyzed porcine gelatin, sodium chloride, monosodium L-glutamate, sodium phosphate dibasic, potassium phosphate
- [P5] gold None, tier None: Q: Is Potassium Chloride included in the list of ingredients for Zoster vaccine?
A: Yes Active Ingredient: a weakened form of the varicella-zoster virus.

Inactive Ingredients: sucrose, hydrolyzed porcine gelatin, sodium chloride, monosodium L-glutamate, sodium phosphate dibasic, potassium phosphate

**Cited:** []  **Error:** None

```
SC1 "The influenza vaccine contains potassium chloride." -> NEE (0.92; S=0.00 R=0.00): P1 irrelevant (tier 1) [entity: The passage only describes potassium chloride as a substance. It does not mention the influenza vaccine.]; P2 irrelevant (tier 2) [entity: The passage describes potassium chloride as a treatment for hypokalemia. It does not mention any vaccine.]; P3 irrelevant (tier 4) [entity: The passage covers only the MMR vaccine, not the influenza vaccine.]; P4 irrelevant (tier 1) [entity: Passage only covers the zoster vaccine, not influenza.]; P5 irrelevant (tier 1) [entity: Passage only covers the zoster vaccine, not influenza.]
SC2 "The MMRV vaccine contains potassium chloride." -> NEE (0.88; S=0.00 R=0.00): P1 irrelevant (tier 1) [entity: The passage only describes potassium chloride as a substance. It does not mention the MMRV vaccine.]; P2 irrelevant (tier 2) [entity: The passage does not mention the MMRV vaccine.]; P3 not_applicable (tier 4) [entity: The passage is about the MMR vaccine, not MMRV, which also contains the varicella component.]; P4 irrelevant (tier 1) [entity: Passage only covers the zoster vaccine, not MMRV.]; P5 irrelevant (tier 1) [entity: Passage only covers the zoster vaccine, not MMRV.]
SC3 "The varicella vaccine contains potassium chloride." -> NEE (0.86; S=0.00 R=0.00): P1 irrelevant (tier 1) [entity: The passage only describes potassium chloride as a substance. It does not mention the varicella vaccine.]; P2 irrelevant (tier 2) [entity: The passage does not mention the varicella vaccine.]; P3 irrelevant (tier 4) [entity: The passage covers only the MMR vaccine, not the varicella vaccine.]; P4 not_applicable (tier 1) [entity: Passage is about the zoster vaccine, not the varicella vaccine, even though both use the varicella-zoster virus.]; P5 not_applicable (tier 1) [entity: Passage is about the zoster vaccine, not the varicella vaccine, though both use varicella-zoster virus.]
SC4 "The rotavirus vaccine contains potassium chloride." -> NEE (0.92; S=0.00 R=0.00): P1 irrelevant (tier 1) [entity: The passage only describes potassium chloride as a substance. It does not mention the rotavirus vaccine.]; P2 irrelevant (tier 2) [entity: The passage does not mention the rotavirus vaccine.]; P3 irrelevant (tier 4) [entity: The passage covers only the MMR vaccine, not the rotavirus vaccine.]; P4 irrelevant (tier 1) [entity: Passage only covers the zoster vaccine, not rotavirus.]; P5 irrelevant (tier 1) [entity: Passage only covers the zoster vaccine, not rotavirus.]
SC5 "The zoster vaccine contains potassium chloride." -> Supported (0.93; S=0.93 R=0.00): P1 irrelevant (tier 1) [entity: The passage only describes potassium chloride as a substance. It does not mention the zoster vaccine.]; P2 irrelevant (tier 2) [entity: The passage does not mention the zoster vaccine.]; P3 irrelevant (tier 4) [entity: The passage covers only the MMR vaccine, not the zoster vaccine.]; P4 supports (tier 1); P5 supports (tier 1)
```

## av-2552  gold=Conflicting  pred=NEE (0.68)  edge=-

**Claim:** The antibiotics gentamicin sulfate and polymyxin b are in vaccines and can cause allergic reactions ranging from mild to life-threatening.

- [P1] gold None, tier None: Q: When would a reaction occur for these substances?
A: When someone is severely allergic
- [P2] gold None, tier None: Q: Is gentamicin Sulphate found in vaccines?
A: It is an antibiotic and used in the production of vaccines to stop bacteria growing in them.

Because of this, only trace amounts of these can end up in vaccines
- [P3] gold None, tier None: Q: Is polymyxin B found in vaccines?
A: It is an antibiotic and used in the production of vaccines to stop bacteria growing in them.

Because of this, only trace amounts of these can end up in vaccines

**Cited:** []  **Error:** None

```
SC1 "The antibiotic gentamicin sulfate is in vaccines." -> Supported (0.64; S=0.64 R=0.00): P1 irrelevant (tier 2) [other: The passage does not mention gentamicin sulfate or whether it is present in vaccines.]; P2 supports (tier 2); P3 not_applicable (tier 2) [entity: The passage names only polymyxin B, not gentamicin sulfate.]
SC2 "The antibiotic polymyxin B is in vaccines." -> Supported (0.68; S=0.68 R=0.00): P1 irrelevant (tier 2) [other: The passage does not mention polymyxin B or whether it is present in vaccines.]; P2 irrelevant (tier 2) [entity: The passage mentions only gentamicin, not polymyxin B.]; P3 supports (tier 2)
SC3 "Gentamicin sulfate in vaccines can cause allergic reactions ranging from mild to life-threatening." -> NEE (0.68; S=0.00 R=0.00): P1 not_applicable (tier 2) [entity: The passage refers only to 'these substances' and never names gentamicin sulfate. It says reactions occur only in severely allergic people, without describing a mild-to-life-threatening range.]; P2 not_applicable (tier 2) [metric: The passage does not discuss allergic reactions; it only says trace amounts may remain.]; P3 irrelevant (tier 2) [entity: The passage does not mention gentamicin or allergic reactions.]
SC4 "Polymyxin B in vaccines can cause allergic reactions ranging from mild to life-threatening." -> NEE (0.68; S=0.00 R=0.00): P1 not_applicable (tier 2) [entity: The passage refers only to 'these substances' and never names polymyxin B. It says reactions occur only in severely allergic people, without describing a mild-to-life-threatening range.]; P2 irrelevant (tier 2) [entity: The passage does not mention polymyxin B or allergic reactions.]; P3 not_applicable (tier 2) [metric: The passage discusses the presence of polymyxin B but not allergic reactions.]
```

## av-0679  gold=Conflicting  pred=Refuted (0.20)  edge=-

**Claim:** In May 2020 cases, numbers and deaths of COVID-19 were in decline, all over America.

- [P1] gold None, tier None: Q: Were Covid-10 cases & deaths in the US declining in May 2020?
A: Cases, generally were declining
- [P2] gold None, tier None: Q: Were Covid-10 cases & deaths in the US declining in May 2020?
A: Deaths generally were declining.
- [P3] gold None, tier None: Q: Is the general decline in Covid-19 cases and deaths evident in all US states?
A: No Some states are seeing new cases rise and some have 'hot spots'.

**Cited:** ['P3']  **Error:** None

```
SC1 "In May 2020, COVID-19 case numbers were in decline all over America." -> Refuted (0.20; S=0.48 R=0.68): P1 supports (tier 2); P2 not_applicable (tier 2); P3 refutes (tier 2)
SC2 "In May 2020, COVID-19 deaths were in decline all over America." -> NEE (0.44; S=0.48 R=0.56): P1 not_applicable (tier 2) [metric: The answer addresses only cases and says nothing about deaths.]; P2 supports (tier 2); P3 refutes (tier 2)
```

## av-1792  gold=Conflicting  pred=Supported (0.82)  edge=-

**Claim:** contraceptive pills can cause cancer.

- [P1] gold None, tier None: Q: Do contraceptive pills causes cancer ?
A: The Pill and cancer

While high dose Pills reduce your risk of cancer of the ovary and womb if used in the long term, it is not clear whether lower dose Pills like Femodene ED also provide the same protective effects. However, it also seems that taking th
- [P2] gold None, tier None: Q: What is the name of birth control pills that causes cancer ?
A: The combined oral contraceptive pill (COCP), often referred to as the birth control pill or colloquially as "the pill", is a type of birth control that is designed to be taken orally by women. It includes a combination of an estrogen
- [P3] gold irrelevant, tier None: Q: What can a Vitamin B17 deficiency cause on the body?
A: A common theory suggests that cancer is caused by a deficiency in vitamin B17

**Cited:** ['P1']  **Error:** None

```
SC1 "Contraceptive pills can cause cancer." -> Supported (0.82; S=0.82 R=0.00): P1 supports (tier 1); P2 not_applicable (tier 4) [metric: The passage describes what the pill is, its history and how widely it is used. It says nothing about cancer risk, even though the question it answers mentions cancer.]; P3 irrelevant (tier 2) [entity: Passage discusses vitamin B17 deficiency as a theorized cause of cancer, not contraceptive pills.]
```

## av-0497  gold=Conflicting  pred=NEE (0.67)  edge=-

**Claim:** Pregnant women are not more susceptible to COVID-19.

- [P1] gold None, tier None: Q: What is this claim based on?
A: Caring for Women Who Are Planning a Pregnancy, Pregnant, or Postpartum During the COVID-19 Pandemic
- [P2] gold None, tier None: Q: What does the JAMA article say about pregnant women & Covid-19?
A: Since its recognition in China in December 2019, coronavirus disease 2019 (COVID-19), caused by severe acute respiratory syndrome coronavirus 2 (SARS-CoV-2), has rapidly spread throughout the world and become a pandemic. Although 
- [P3] gold None, tier None: Q: What do the WHO guidelines say about the risks of Covid-19 for pregnant women?
A: Pregnant women or recently pregnant women who are  older, overweight, and have pre-existing medical conditions such as hypertension and diabetes seem to have an increased  risk of developing severe COVID-19
Due to c
- [P4] gold None, tier None: Q: Are pregnant women at risk of serious illness due to COVID-19?
A: Pregnant women might be at increased risk for severe COVID-19 illness. To reduce severe COVID-19–associated illness, pregnant women should be aware of their potential risk for severe COVID-19 illness. Prevention of COVID-19 should 
- [P5] gold None, tier None: Q: Are pregnant women at risk of serious illness due to COVID-19?
A: The overall risk of COVID-19 to pregnant women is low. However, pregnant women who have COVID-19 appear more likely to develop respiratory complications requiring intensive care than women who aren't pregnant, according to the Cent

**Cited:** []  **Error:** None

```
SC1 "Pregnant women are not more susceptible to COVID-19 than non-pregnant people." -> NEE (0.67; S=0.00 R=0.00): P1 not_applicable (tier 1) [other: The passage gives only an article title about caring for pregnant women during COVID-19. It reports nothing on susceptibility compared with non-pregnant people.]; P2 not_applicable (tier 1); P3 not_applicable (tier 1) [metric: The passage addresses the risk of severe COVID-19 in pregnant women with risk factors, not susceptibility to infection. It also makes no explicit comparison with non-pregnant people.]; P4 not_applicable (tier 1) [metric: The passage addresses the risk of severe illness once infected, not susceptibility to infection.]; P5 not_applicable (tier 4) [metric: The passage addresses severity of illness (ICU and ventilator need) among infected pregnant women, not susceptibility to infection. It also notes that the overall risk is low.]
```

## av-0968  gold=Conflicting  pred=Refuted (0.75)  edge=-

**Claim:** A Madagascan herbal drink called Covid-Organics, is a treatment or a cure, for COVID-19.

- [P1] gold None, tier None: Q: What are the main ingredients of Covid-Organics?
A: The Covid-Organics is composed of 62% Artemisia and other medicinal plants with antiseptic properties, bronchial thinner used in the composition of traditional remedies for years.
(Google Translate)
- [P2] gold None, tier None: Q: What does World Health Organisation (WHO) say about the use of Artemisia to treat COVID-19?
A: Medicinal plants such as Artemisia annua are being considered as possible treatments for COVID-19 and should be tested for efficacy and adverse side effects.
- [P3] gold None, tier None: Q: Has any testing of the use of Artemisia been carried out to treat COVID-19?
A: The Max Planck Institute of Colloids and Interfaces, Potsdam (Germany) will collaborate with ArtemiLife Inc., a US based company and medical researchers in Denmark and Germany to test Artemisia annua plant extract and 
- [P4] gold None, tier None: Q: Have any results been published on the testing?
A: Research conducted after the claim date:

Can Artemisia herba-alba Be Useful for Managing COVID-19 and Comorbidities? {Molecules 2022, 27(2), 492; https://doi.org/10.3390/molecules27020492
Received: 17 November 2021 / Revised: 10 January 2022 / A

**Cited:** ['P1']  **Error:** None

```
SC1 "Covid-Organics, a Madagascan herbal drink, is a treatment or a cure for COVID-19." -> Refuted (0.75; S=0.00 R=0.75): P1 not_applicable (tier 2) [metric: The passage describes the drink's ingredients, not whether it treats or cures COVID-19.]; P2 not_applicable (tier 1) [entity: The passage discusses Artemisia annua in general, not the Covid-Organics drink specifically.]; P3 not_applicable (tier 1) [entity: The passage covers planned lab tests of Artemisia annua extract in general, not the Covid-Organics drink. It only says testing will happen and reports no results.]; P4 not_applicable (tier 1) [entity: The passage studies Artemisia herba-alba phytochemicals in silico. It does not test the Covid-Organics drink, which reportedly uses Artemisia annua.]; P1 refutes (tier 1)
```

## av-3183  gold=Conflicting  pred=NEE (0.83)  edge=-

**Claim:** More people who wear masks become sick with COVID-19 compared to non-mask wearers

- [P1] gold None, tier None: Q: In the study, which prompted the claim that more people who wear masks become infected with the COVID-19 virus than people who don't, how many participants were there?
A: There were 314 participants in the study. 154 had tested positive for COVID-19 (case-patients), while 160 had tested negative 
- [P2] gold None, tier None: Q: How many people in the survey reported to have never used a mask?
A: 11 People reported never wearing a mask.
- [P3] gold None, tier None: Q: How many people in the survey reported to have aways used a mask?
A: 216 People reported always wearing a mask.

**Cited:** []  **Error:** None

```
SC1 "More people who wear masks become sick with COVID-19 compared to people who do not wear masks." -> NEE (0.83; S=0.00 R=0.00): P1 not_applicable (tier 2) [metric: The passage reports only the study's sample size and its case/control split. It gives no comparison of infection rates between mask wearers and non-wearers.]; P2 not_applicable (tier 2) [metric: The passage only reports how many survey respondents never wore a mask. It gives no comparison of COVID-19 illness rates between mask wearers and non-wearers.]; P3 not_applicable (tier 2) [metric: The passage gives only a count of respondents who always wore masks. It does not compare COVID-19 illness rates between mask wearers and non-wearers.]
```

## av-3049  gold=Conflicting  pred=Supported (0.95)  edge=-

**Claim:** Dogs can smell COVID-19 on humans.

- [P1] gold None, tier None: Q: Can sniffer dogs be used to detect Covid-19?
A: Yes Around the world, canines are being trained to detect the whiff of COVID-19 infections.
- [P2] gold None, tier None: Q: Where have Covid 19 sniffer dogs been trialled?
A: Helsinki, Finland
- [P3] gold None, tier None: Q: Where have Covid 19 sniffer dogs been trialled?
A: Italy.
- [P4] gold None, tier None: Q: Are sniffer dogs being used to detect Covid-19?
A: There is variation in how well individual dogs perform, trial groups need to boost their sample sizes before the wider scientific community can evaluate how useful the dogs might be.
- [P5] gold None, tier None: Q: What have studies found about sniffer dogs detecting COVID-19?
A: A group in France, led by veterinary scientist Dominique Grandjean at the National Veterinary School of Alfort near Paris, posted its work3 on the preprint server bioRxiv in June. The researchers, who included Sarkis, trained 8 dog

**Cited:** ['P1', 'P2', 'P3', 'P5']  **Error:** None

```
SC1 "Dogs can smell COVID-19 on humans." -> Supported (0.95; S=0.95 R=0.00): P1 supports (tier 1); P2 supports (tier 2); P3 supports (tier 2); P4 not_applicable (tier 1); P5 supports (tier 1)
```

## av-2881  gold=Conflicting  pred=Supported (0.70)  edge=-

**Claim:** Garlic can kill brain cancer cells

- [P1] gold None, tier None: Q: Have any studies been conducted on the effect of garlic on cancer cells?
A: Yes Dr. Rohini Karandikar, a science education researcher at the Homi Bhabha Centre for Science Education (HBCSE). She explained that although many studies have been conducted regarding the effect of garlic on cancer cell
- [P2] gold None, tier None: Q: How much garlic does someone have to consume to reduce the risk of cancer?
A: If garlic consumption does reduce the risk of cancer, the amount needed to lower risk remains unknown.
- [P3] gold None, tier None: Q: Has there been research on whether garlic can kill tumour cells?
A: Yes Dr Arabinda Das, and colleagues from the Medical University of South Carolina carried out this research. The study was funded in part by the National Cancer Institute and the National Institute of Neurological Disorders and S
- [P4] gold None, tier None: Q: What was found by Dr Arabinda Das and colleagues from the Medical University of South Carolina when researching garlic's effects on tumour cells?
A: The researchers grew human glioblastoma (a type of brain tumour) cells in the laboratory. They then treated some of these cells with increasing conc
- [P5] gold None, tier None: Q: What did the NHS Knowledge Service make of this study?
A: This was a laboratory study, and no conclusions about the effects of garlic on human health can be drawn from it.

This study did not look at the effects of eating garlic in people who have glioblastoma; it also did not look at whether eat

**Cited:** ['P4', 'P5']  **Error:** None

```
SC1 "Garlic can kill brain cancer cells" -> Supported (0.70; S=0.70 R=0.00): P1 not_applicable (tier 4); P2 not_applicable (tier 1) [metric: The passage discusses garlic consumption and general cancer risk reduction, not the killing of brain cancer cells.]; P3 not_applicable (tier 1); P4 supports (tier 1); P5 supports (tier 1)
```

## av-1028  gold=Conflicting  pred=Refuted (0.82)  edge=-

**Claim:** Novel coronavirus is an airbourne virus and remains infectious in the air for 8 hours.

- [P1] gold None, tier None: Q: Is Corona virus an "airbourne" Virus?
A: Yes, When an infected person coughs, sneezes, or talks, droplets or tiny particles called aerosols carry the virus into the air from their nose or mouth. Anyone who is within 6 feet of that person can breathe it into their lungs. Airborne transmission. Res
- [P2] gold None, tier None: Q: Is Corona virus an "airbourne" Virus?
A: Yes,
- [P3] gold None, tier None: Q: How long does corona virus last in the air?
A: Upto 3 hours.
- [P4] gold None, tier None: Q: How long does corona virus last in the air?
A: Up to 3 hours.
- [P5] gold None, tier None: Q: Can Corona virus be caught in any other ways than being airbourne?
A: Yes it can be caught by touching infected surfaces.

SARS-CoV-2 was more stable on plastic and stainless steel than on copper and cardboard, and viable virus was detected up to 72 hours after application to these surfaces (Figu

**Cited:** ['P1']  **Error:** None

```
SC1 "The novel coronavirus is an airborne virus." -> Supported (0.85; S=0.85 R=0.00): P1 supports (tier 1); P2 supports (tier 1); P3 not_applicable (tier 1); P4 not_applicable (tier 1); P5 not_applicable (tier 1)
SC2 "The novel coronavirus remains infectious in the air for 8 hours." -> Refuted (0.82; S=0.00 R=0.82): P1 not_applicable (tier 1, numbers hedge_mismatch); P2 irrelevant (tier 1) [metric: The passage only says the virus is airborne. It gives no duration of infectiousness in the air.]; P3 not_applicable (tier 1, numbers hedge_mismatch); P4 not_applicable (tier 1, numbers hedge_mismatch); P5 not_applicable (tier 1, numbers hedge_mismatch) [condition: Passage reports stability on surfaces, not in aerosols/air.]; P1 refutes (tier 1)
```

## av-3428  gold=Conflicting  pred=Refuted (0.20)  edge=-

**Claim:** These unlicensed vaccines will be administered by non-medical staff, such as your employer in the UK.

- [P1] gold None, tier None: Q: What vaccines does the claim refer to?
A: COVID-19 vaccines
- [P2] gold None, tier None: Q: Were Covid vaccines unlicensed in 2020
A: Until the end of December 2020, EU legislation requires biotechnological medicines which include COVID-19 vaccines to be authorised via the European Medicines Agency, and a marketing authorisation granted by them would automatically be valid in the UK.
- [P3] gold None, tier None: Q: were Covid vaccines allowed to be administered by non-medical staff, such as employers in the UK?
A: someone other than a registered healthcare professional may actually be administering the unlicensed vaccines
- [P4] gold None, tier None: Q: Will anyone other than a registered healthcare professional be trained to administer a vaccine first?
A: Yes A protocol would provide the definition for the training and competence requirements of vaccinators
- [P5] gold None, tier None: Q: Will employers be allowed to administer a covid vaccine?
A: No U.K Human Medicine Regulations make no mention of this.

**Cited:** ['P5']  **Error:** None

```
SC1 "Unlicensed vaccines will be administered by non-medical staff, such as employers, in the UK." -> Refuted (0.20; S=0.55 R=0.75): P1 not_applicable (tier 1) [metric: The passage only says the claim concerns COVID-19 vaccines. It says nothing about who would administer them or whether non-medical staff or employers would do so.]; P2 not_applicable (tier 1) [metric: The passage covers how COVID-19 vaccines are licensed through the EMA. It says nothing about who would administer them, and does not mention non-medical staff or employers.]; P3 supports (tier 1); P4 not_applicable (tier 1); P5 refutes (tier 1)
```

## av-0754  gold=Conflicting  pred=NEE (0.56)  edge=-

**Claim:** Ingredients in this years flu shots include mercury, antifreeze, phenol, animal blood, animal viruses and formaldehyde.

- [P1] gold None, tier None: Q: Is mercury in the flu shot 2020?
A: Thimerosal is a preservative used in multi-dose vials of the flu vaccine to keep them free from contamination and contains an organic form of mercury called ethyl mercury.

Ethyl mercury is not the same as methyl mercury, which may be found in fish and shellfis
- [P2] gold None, tier None: Q: Is antifreeze in the flu shot 2020?
A: The vaccine does not contain squalene, which has been accused – also without good evidence – of causing Gulf War syndrome.
- [P3] gold None, tier None: Q: Is phenol in the 2020 flu shot?
A: Phenol is used as a preservativeTrusted Source in at least four vaccines. It helps keep bacteria from growing in and contaminating the vaccine solutions.

Pneumovax 23 for conditions like pneumonia and meningitis
Typhim Vi for typhoid fever
ACAM2000 for smallpox
- [P4] gold None, tier None: Q: Are animal viruses in the 2020 flu shot?
A: Many flu vaccines are made by growing the viruses inside fertilized chicken eggs. This means that they contain a small amount of egg protein.

A newer version of the vaccine, called Flucelvax, is grown in animal cells instead.
- [P5] gold None, tier None: Q: Is Formaldehyde in the 2020 flu shot?
A: Vaccine skeptics point to inactive ingredients used in some versions of flu vaccines. Thimerosal is used as a preservative and formaldehyde is used in killing the live virus to make it inactivated, as noted above. Repeated studies have shown that these sub

**Cited:** []  **Error:** None

```
SC1 "This year's flu shots contain mercury as an ingredient." -> Supported (0.70; S=0.70 R=0.00): P1 supports (tier 1); P2 irrelevant (tier 2) [metric: The passage says nothing about mercury; it only mentions squalene.]; P3 irrelevant (tier 2) [metric: The passage discusses only phenol, not mercury.]; P4 irrelevant (tier 2) [metric: The passage does not mention mercury.]; P5 not_applicable (tier 3)
SC2 "This year's flu shots contain antifreeze as an ingredient." -> NEE (0.84; S=0.00 R=0.00): P1 irrelevant (tier 1) [metric: Passage does not discuss antifreeze.]; P2 not_applicable (tier 2) [metric: The question mentions antifreeze, but the answer only addresses squalene, not antifreeze. The source is a 2009 article.]; P3 irrelevant (tier 2) [metric: The passage discusses only phenol, not antifreeze.]; P4 irrelevant (tier 2) [metric: The passage does not mention antifreeze.]; P5 irrelevant (tier 3) [metric: The passage does not mention antifreeze.]
SC3 "This year's flu shots contain phenol as an ingredient." -> NEE (0.56; S=0.00 R=0.44): P1 irrelevant (tier 1) [metric: Passage does not discuss phenol.]; P2 irrelevant (tier 2) [metric: Phenol is not discussed.]; P3 refutes (tier 2); P4 irrelevant (tier 2) [metric: The passage does not mention phenol.]; P5 irrelevant (tier 3) [metric: The passage does not mention phenol.]
SC4 "This year's flu shots contain animal blood as an ingredient." -> NEE (0.85; S=0.00 R=0.00): P1 irrelevant (tier 1) [metric: Passage does not discuss animal blood.]; P2 irrelevant (tier 2) [metric: Animal blood is not discussed.]; P3 irrelevant (tier 2) [metric: The passage discusses only phenol, not animal blood.]; P4 irrelevant (tier 2) [metric: The passage mentions egg protein and animal cells but not animal blood.]; P5 irrelevant (tier 3) [metric: The passage does not mention animal blood.]
SC5 "This year's flu shots contain animal viruses as an ingredient." -> NEE (0.78; S=0.00 R=0.00): P1 irrelevant (tier 1) [metric: Passage does not discuss animal viruses.]; P2 irrelevant (tier 2) [metric: Animal viruses are not discussed.]; P3 irrelevant (tier 2) [metric: The passage discusses only phenol, not animal viruses.]; P4 not_applicable (tier 2); P5 irrelevant (tier 3) [metric: The passage mentions inactivated virus but not animal viruses.]
SC6 "This year's flu shots contain formaldehyde as an ingredient." -> NEE (0.70; S=0.30 R=0.00): P1 irrelevant (tier 1) [metric: Passage does not discuss formaldehyde.]; P2 irrelevant (tier 2) [metric: Formaldehyde is not discussed.]; P3 irrelevant (tier 2) [metric: The passage discusses only phenol, not formaldehyde.]; P4 irrelevant (tier 2) [metric: The passage does not mention formaldehyde.]; P5 supports (tier 3)
```

## av-0156  gold=Conflicting  pred=Supported (0.60)  edge=-

**Claim:** You can test too much for Covid-19.

- [P1] gold None, tier None: Q: Can you overtest for COVID-19?
A: Frequent testing of the entire population would help identify so-called hidden hidden carriers — individuals infected with SARS-CoV-2, the virus that causes Covid-19, but who have no symptoms of it. They seem to play an important role in the spread of Covid-19. I
- [P2] gold None, tier None: Q: What are the downsides of overtesting for COVID-19?
A: There are also the harms of Covid-19 testing to consider.

Perhaps the biggest challenge is false negatives — tests signaling no infection in those who are indeed infected. Covid-19 testing is typically performed on samples from behind the no
- [P3] gold None, tier None: Q: When should you get tested for COVID-19?
A: You should always get tested when you have symptoms for COVID-19.

You should also get tested when you’ve had close contact with someone who has Covid. Test 3 to 5 days after your exposure. Testing earlier to find out if you’re positive is optional.

Al
- [P4] gold None, tier None: Q: What are the benefits of frequent COVID-19 testing?
A: Frequent testing of the entire population would help identify so-called hidden hidden carriers — individuals infected with SARS-CoV-2, the virus that causes Covid-19, but who have no symptoms of it. They seem to play an important role in the 
- [P5] gold None, tier None: Q: What are the downsides of frequent COVID-19 testing?
A: There are also the harms of Covid-19 testing to consider.

Perhaps the biggest challenge is false negatives — tests signaling no infection in those who are indeed infected. Covid-19 testing is typically performed on samples from behind the n

**Cited:** ['P2', 'P5']  **Error:** None

```
SC1 "It is possible to test too much for Covid-19." -> Supported (0.60; S=0.60 R=0.00): P1 not_applicable (tier 2); P2 supports (tier 2); P3 not_applicable (tier 1) [other: The passage gives guidance on when to get tested. It does not address whether testing can be excessive at the individual or population level, and its date is unknown.]; P4 not_applicable (tier 2); P5 supports (tier 2)
```

## av-1135  gold=Conflicting  pred=NEE (0.46)  edge=-

**Claim:** The coronavirus is spreading so fast that it will infect 70% of humanity in 2020.

- [P1] gold None, tier None: Q: Did COVID 19 projections vary?
A: Yes Marc Lipsitch from Harvard University, who cautions that 40-70% of the world's population will become infected
- [P2] gold None, tier None: Q: Did COVID 19 projections vary?
A: Yes Coronavirus 'could infect 60% of global population if unchecked'
- [P3] gold None, tier None: Q: Were these projections based on the virus not being controlled?
A: Yes The coronavirus epidemic could spread to about two-thirds of the world’s population if it cannot be controlled, according to Hong Kong’s leading public health epidemiologist.
- [P4] gold None, tier None: Q: What measures did countries introduce controls to stop the spread of COVID?
A: Towns and cities have been locked down and large gatherings banned.
Restrictions have been imposed on travellers from hard-hit areas, such as China, Italy and Iran.
Major sporting events, carnivals and events have been
- [P5] gold None, tier None: Q: What was the world's estimated population in 2020?
A: Around 7.6 billion people

**Cited:** []  **Error:** None

```
SC1 "The coronavirus is spreading so fast that it will infect 70% of humanity in 2020." -> NEE (0.46; S=0.00 R=0.54): P1 not_applicable (tier 2) [time: The passage gives an expert projection of 40-70% infected with no timeframe; the claim asserts 70% within 2020.]; P2 not_applicable (tier 2) [condition: The passage reports an expert's hypothetical projection of 60% infection 'if unchecked', with no time frame. It does not say the virus will infect 70% of humanity in 2020.]; P3 not_applicable (tier 2) [condition: The passage gives a conditional projection that holds only if the virus is not controlled. It gives no timeframe of 2020 and no definitive prediction, whereas the claim asserts that 70% will certainly be infected in 2020.]; P4 irrelevant (tier 2) [metric: The passage describes measures taken to control spread. It gives no projection of the share of humanity that would be infected in 2020.]; P5 irrelevant (tier 1) [metric: The passage gives only the world population estimate and says nothing about coronavirus spread or infection rates.]; P1 refutes (tier 2)
```

## av-0774  gold=NEE  pred=Supported (0.78)  edge=-

**Claim:** Face masks cause inadvertent harm?

- [P1] gold None, tier None: Q: In what setting does the claim say face masks cause inadvertent harm?
A: Breathing over and over exhaled air turns into carbon dioxide, which is why we feel dizzy.
- [P2] gold None, tier None: Q: Is there any data on face masks causing Discomfort and dizziness from breathing resistance of a face mask?
A: Yes A study did look at the various effects of wearing a mask and the corresponding stress on different physiological activities such as breathing,
- [P3] gold None, tier None: Q: What did the study find from face masks and breathing difficulty?
A: the conclusion was that in general increased physical activity leads to more oxygen demand at our tissue level; hence, there could be a less efficient exchange of airflow. But the severity of this also differed from the wearing 
- [P4] gold None, tier None: Q: Are there any other studies?
A: Yes another fascinating study among surgeons who routinely wear the ‘surgical mask’ for operations, there was an increase in heart rates and a decrease in oxygen saturation of their blood, after one hour of putting on this type of mask. But the researchers reported

**Cited:** ['P1', 'P2', 'P4']  **Error:** None

```
SC1 "Face masks cause inadvertent harm?" -> Supported (0.78; S=0.78 R=0.00): P1 supports (tier 4); P2 supports (tier 1); P3 not_applicable (tier 1); P4 supports (tier 1)
```

## av-3210  gold=NEE  pred=Refuted (0.70)  edge=-

**Claim:** The CDC has said over 98,000 people had non-COVID related deaths because of hospitals that were closed down for non-essential services

- [P1] gold None, tier None: Q: Have 98,000 people had non-COVID related deaths because of hospitals that were closed down for non-essential services?
A: A July report in the Journal of the American Medical Association found 87,000 excess deaths nationwide from March 1 to April 25, with 45 percent of those, or more than 30,000,
- [P2] gold None, tier None: Q: Have the CDC reported on this?
A: A CDC report posted Tuesday said an estimated 299,028 excess deaths (above the expected baseline) occurred from late January through Oct. 3 in the United States.

About 198,000, or two-thirds, were attributed to COVID-19, the CDC said. This leaves about 100,000 e
- [P3] gold irrelevant, tier None: Q: What age range has the highest COVID-19 death rate?
A: As of April 14, 72.3 percent of the 6,839 COVID-19 deaths in New York City had occurred among people over the age of 65, according to the New York City Department of Health.

**Cited:** ['P2']  **Error:** None

```
SC1 "The CDC has said over 98,000 people had non-COVID related deaths because of hospitals that were closed down for non-essential services." -> Refuted (0.70; S=0.00 R=0.70): P1 not_applicable (tier 1, numbers contradicts) [metric: The passage reports excess deaths not attributed to COVID-19 from a JAMA study, not a CDC statement on deaths caused by hospital closures for non-essential services.]; P2 not_applicable (tier 1, numbers match) [metric: The CDC report gives about 100,000 excess deaths not attributed to COVID-19. It does not attribute those deaths to hospital closures for non-essential services, so the claimed causal metric is not what the CDC measured.]; P3 irrelevant (tier 4) [entity: The passage covers COVID-19 deaths by age in NYC. It says nothing about any CDC statement on non-COVID deaths caused by hospital closures.]; P2 refutes (tier 1)
```

## av-2885  gold=NEE  pred=Refuted (0.87)  edge=-

**Claim:** A Biology Experiment By 9th Grade Students Reveals A Dark Truth About Wi-Fi & Gains The Attention Of Scientists

- [P1] gold None, tier None: Q: What happened in the experiment?
A: Some students in Denmark did a school experiment and found cress growing near wi-fi routers went brown.
Apparently the researchers (some 15-year-old schoolchildren, in a classroom experiment in Denmark), decided to run the experiment after noticing they had tro
- [P2] gold None, tier None: Q: What did experts think of the experiment?
A: The suggestion by scientists interviewed about the research is that routers give out heat, and this probably dried out the cress in the rooms with the routers in, so equivalent water was not enough for them.

There have been suggestions that the light 
- [P3] gold None, tier None: Q: Did a biology experiment by ninth grade students reveal a "dark truth" about the dangers of Wi-Fi?
A: No, that is not clear: The study was conducted as a classroom experiment without the proper scientific controls of a professional lab experiment. The girls take 400 seeds and separated them out a

**Cited:** ['P2', 'P3']  **Error:** None

```
SC1 "A Biology Experiment By 9th Grade Students Reveals A Dark Truth About Wi-Fi & Gains The Attention Of Scientists" -> Refuted (0.87; S=0.00 R=0.87): P1 not_applicable (tier 2); P2 refutes (tier 2); P3 refutes (tier 2)
```

## av-1367  gold=NEE  pred=Supported (0.70)  edge=-

**Claim:** The World Health Organization reports that in 2018, 4% of deaths in Nigeria were caused by cancer.

- [P1] gold None, tier None: Q: How many deaths were there yearly in Nigeria?
A: It is estimated that in 2016 there were 2.13 million deaths in Nigeria, 4% of them due to cancer.
- [P2] gold None, tier None: Q: What's the percentage of deaths caused by cancer in 2018 in Nigeria?
A: Mortality from CVD, cancer, diabetes, or CRD between ages 30 and 70 among females is 17.1%.
 
Mortality from CVD, cancer, diabetes, or CRD between ages 30 and 70 among males is 16.3%.
- [P3] gold None, tier None: Q: Are there any other studies about the number of deaths from cancer in Nigeria?
A: In 2018, no less than 115,950 Nigerians were diagnosed with cancer, and 70,327 died from the disease, according to figures from the Global Cancer Observatory – up from 102,079 new cancer cases and 72,000 cancer deat

**Cited:** ['P1']  **Error:** None

```
SC1 "According to the World Health Organization, 4% of deaths in Nigeria in 2018 were caused by cancer." -> Supported (0.70; S=0.70 R=0.00): P1 supports (tier 1, numbers match); P2 not_applicable (tier 1, numbers contradicts) [metric: The passage reports the combined mortality risk from four NCDs for ages 30-70, not the share of all deaths caused by cancer.]; P3 not_applicable (tier 2) [metric: Passage gives an absolute count of cancer deaths from the Global Cancer Observatory, not the share of all deaths reported by WHO.]
```

## av-0112  gold=NEE  pred=Refuted (0.70)  edge=-

**Claim:** COVID-19 medical face masks are designed to be worn differently depending on the health of the wearer, masks should be worn colored side out if you are sick and do not want to spread germs around and the white side of the mask is the filter part to be worn facing out when the wearer is not sick, to prevent germs from getting in.

- [P1] gold None, tier None: Q: Has any guidance been issued regarding the correct usage of masks?
A: The World Health Organisation (WHO) produced an infographic which includes the instruction to 'ensure the colored-side faces outwards.'
- [P2] gold None, tier None: Q: how is the face mask properly put on
A: it was worn properly, the face mask is not touched when it is worn.
- [P3] gold irrelevant, tier None: Q: How do masks help with the spread of Covid-19?
A: A well-fitting mask keeps the virus from reaching others. It can also protect the wearer from becoming infected. Also, masks stop people from touching their mouths and faces.

**Cited:** ['P1']  **Error:** None

```
SC1 "COVID-19 medical face masks are designed to be worn differently depending on the health of the wearer." -> Refuted (0.65; S=0.00 R=0.65): P1 refutes (tier 1); P2 not_applicable (tier 4) [metric: The passage only says the mask should not be touched once worn; it says nothing about orientation depending on the wearer's health.]; P3 not_applicable (tier 2) [metric: The passage describes general mask benefits, not wearing orientation by health status.]
SC2 "Medical face masks should be worn colored side out if the wearer is sick and does not want to spread germs." -> Supported (0.60; S=0.60 R=0.00): P1 supports (tier 1); P2 irrelevant (tier 4) [metric: There is no mention of wearing the colored side out.]; P3 irrelevant (tier 2) [metric: There is no mention of which side should face out.]
SC3 "The white side of the medical face mask is the filter part." -> NEE (0.82; S=0.00 R=0.00): P1 irrelevant (tier 1) [metric: The passage does not describe what the white side's function is.]; P2 irrelevant (tier 4) [metric: There is no mention of the white side or of a filter.]; P3 irrelevant (tier 2) [metric: There is no mention of the mask layers or the filter side.]
SC4 "Medical face masks should be worn white side out when the wearer is not sick, to prevent germs from getting in." -> Refuted (0.70; S=0.00 R=0.70): P1 refutes (tier 1); P2 irrelevant (tier 4) [metric: There is no mention of wearing the white side out.]; P3 not_applicable (tier 2) [metric: The passage says masks can protect the wearer, but says nothing about which side should face out.]
```

## av-1533  gold=NEE  pred=Refuted (0.62)  edge=-

**Claim:** Burn pits - open air waste incineration sites — are behind the purported increase in brain cancer in veterans.

- [P1] gold None, tier None: Q: Is there a prevalence of brain cancer in veterans of the iraq war more than veterans of other war efforts
A: The prevalence of brain cancer in the veterans of the gulf war and Iraq war are the same at 0.03%
- [P2] gold None, tier None: Q: Are there a group of veterans that have higher prevalence of brain cancer than the veterans of the Iraq  war
A: The Vietnam veterans have higher prevalence at 0.04%
- [P3] gold None, tier None: Q: Are there a group of veterans that have higher prevalence of brain cancer than the veterans of the Iraq  war
A: Yes The Vietnam veterans have higher prevalence at 0.04%
- [P4] gold None, tier None: Q: Is there a co-relation between burn pits and brain cancer
A: It is unable to say whether long-term health effects are likely to result from exposure to emissions from the burn pit
- [P5] gold None, tier None: Q: What war does the claim refer to that the veterans in the claim are returning from?
A: The Iraq war.

**Cited:** ['P1']  **Error:** None

```
SC1 "Burn pits (open air waste incineration sites) are behind the purported increase in brain cancer in veterans." -> Refuted (0.62; S=0.00 R=0.62): P1 not_applicable (tier 1) [metric: The passage reports brain cancer prevalence in veterans of two wars but says nothing about burn pits or any cause of brain cancer.]; P2 not_applicable (tier 1) [metric: The passage compares brain cancer prevalence across veteran cohorts. It does not address burn pits as a cause.]; P3 not_applicable (tier 1) [entity: The passage compares brain cancer prevalence across veteran cohorts. It does not discuss burn pits or whether they cause brain cancer.]; P4 not_applicable (tier 4); P5 irrelevant (tier 4) [other: The passage only identifies the war (Iraq) the veterans are returning from. It says nothing about burn pits or brain cancer causation.]; P1 refutes (tier 1)
```

## av-1699  gold=NEE  pred=Refuted (0.89)  edge=-

**Claim:** Alkaline foods keep you from getting cancer.

- [P1] gold None, tier None: Q: Does an Alkaline Diet help prevent cancer?
A: There is no evidence to prove  this.
- [P2] gold None, tier None: Q: Has any research been done about alkaline water and cancer?
A: Yes - conclusion - Promotion of alkaline diet and alkaline water to the public for cancer prevention or treatment is not justified.

Despite the promotion of the alkaline diet and alkaline water by the media and salespeople, there is 
- [P3] gold irrelevant, tier None: Q: What is cancer
A: Cancer is when abnormal cells divide in an uncontrolled way

**Cited:** ['P1', 'P2']  **Error:** None

```
SC1 "Eating alkaline foods prevents people from getting cancer." -> Refuted (0.89; S=0.00 R=0.89): P1 refutes (tier 2); P2 refutes (tier 1); P3 irrelevant (tier 1) [other: The passage only defines cancer and says nothing about alkaline foods or cancer prevention.]
```
