# Errors: S2

## av-0707  gold=Supported  pred=NEE (0.52)  edge=-

**Claim:** Nigeria was able to produce vaccines in the 1970s and 1980s,

- [P1] gold None, tier None: Q: Were yellow fever vaccines produced in Nigeria
A: Yes A report showed that yellow fever vaccines were being produced at Federal Vaccine Production Laboratories, Yaba,
Lagos
- [P2] gold None, tier None: Q: what year were these yellow fever vaccines being produced
A: Over one million vaccines were produced between 1976 to 1987
- [P3] gold irrelevant, tier None: Q: How many COVID-19 vaccines did Nigeria produce in 2020?
A: Nigeria did not produce any COVID-19 vaccines in 2020.

**Cited:** []  **Error:** None

```
SC1 "Nigeria was able to produce vaccines in the 1970s and 1980s." -> NEE (0.52; S=0.48 R=0.00): P1 supports (tier 2); P2 supports (tier 2); P3 not_applicable (tier 3) [time: The passage covers COVID-19 vaccine production in 2020, not vaccine production capability in the 1970s and 1980s.]
```

## av-2473  gold=Supported  pred=NEE (0.70)  edge=-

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
SC1 "A Boeing 737 Max 8 crashed in Ethiopia." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 3) [other: The passage does not mention the crash in Ethiopia.]; P2 irrelevant (tier 1) [other: The passage discusses the Lion Air 610 accident and the FAA's response to it. It does not mention the Ethiopia crash.]; P3 irrelevant (tier 2) [other: The passage does not mention the Ethiopia crash.]
SC2 "The Boeing 737 Max 8 continues to fly in the United States." -> Supported (0.60; S=0.60 R=0.00): P1 irrelevant (tier 3) [metric: The passage covers the software deployment, not whether the plane continues to fly in the US.]; P2 irrelevant (tier 1) [other: The passage says nothing about whether the 737 Max 8 continues to fly in the US.]; P3 supports (tier 2)
SC3 "The FAA said software updates for the Boeing 737 Max 8 are likely coming." -> NEE (0.70; S=0.30 R=0.00): P1 supports (tier 3); P2 not_applicable (tier 1) [metric: The passage lists FAA actions such as the AD and the MCAS review. It does not state that software updates are likely coming.]; P3 irrelevant (tier 2) [other: The passage does not mention any FAA statement about software updates.]
```

## av-0202  gold=Supported  pred=NEE (0.72)  edge=-

**Claim:** COVID Outbreak Discovered in Oregon Minks

- [P1] gold None, tier None: Q: Can Mink contract Covid_19?
A: Minks were infected following exposure from infected humans. Minks can act as a reservoir of SARS-CoV-2, passing the virus between them, and pose a risk for virus spill-over from mink to humans. People can then transmit this virus within the human population. Additi
- [P2] gold None, tier None: Q: Are minks susceptible to covid_19 ?
A: ink are highly susceptible to SARS-CoV-2, the virus that causes COVID-19. Pair this fact with the crowded, filthy conditions on fur farms, and a disastrous and deadly public health situation is inevitable.
- [P3] gold None, tier None: Q: Was COVID Outbreak Discovered in Oregon Minks?A
A: Mink on fur farms in Michigan, Oregon, Utah, and Wisconsin have tested positive for COVID-19. Research now shows that infected mink may contract the virus from humans and can transmit SARS-CoV-2 back to humans. This cycle has led to the developme

**Cited:** []  **Error:** None

```
SC1 "A COVID outbreak was discovered in minks in Oregon." -> NEE (0.72; S=0.28 R=0.00): P1 not_applicable (tier 1) [entity: The passage discusses mink infection in general, in the context of Denmark. It does not mention an outbreak in Oregon.]; P2 not_applicable (tier 3) [condition: The passage describes mink susceptibility to COVID-19 in general. It does not mention Oregon or any discovered outbreak.]; P3 supports (tier 3)
```

## av-1043  gold=Refuted  pred=NEE (1.00)  edge=-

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
SC1 "Clapping hands kills the coronavirus." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 2) [metric: The passage describes clapping as a gesture of thanks to essential workers, not as a means of killing the virus. It makes no statement about virus-killing.]; P2 not_applicable (tier 1) [metric: The passage only reports that WHO's advice pages do not mention or recommend clapping. It gives no evidence on whether clapping actually kills the virus, so absence of a recommendation is not a direct test of the claim.]; P3 irrelevant (tier 1) [metric: The passage addresses whether the coronavirus is airborne. It says nothing about clapping hands killing the virus.]
```

## av-0689  gold=Refuted  pred=NEE (1.00)  edge=-

**Claim:** In the UK 118,000 care home residents had been tested for Covid-19 as of mid-May 2020

- [P1] gold None, tier None: Q: Where did 118, 000 as a number of tested individuals come from
A: It represents the number of tests that were registered and the number of individuals that were actually tested
- [P2] gold None, tier None: Q: What is the number of care home residents that have been tested for the virus
A: Residents in care homes	tested is 100,900
- [P3] gold irrelevant, tier None: Q: what was the global death toll for Covid 19 by mid 2020?
A: By April 11 2020 global death toll had reached 100.000

**Cited:** []  **Error:** None

```
SC1 "In the UK, 118,000 care home residents had been tested for Covid-19 as of mid-May 2020." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 1, numbers match) [other: The passage says 118,000 covers both tests registered and individuals tested, without saying they were care home residents or giving a date. The page covers statistics to 8 July 2020, not mid-May.]; P2 not_applicable (tier 1, numbers contradicts) [time: The passage reports care home testing statistics up to 8 July 2020, not as of mid-May 2020. The scope may also differ (a specific testing programme, possibly England only).]; P3 irrelevant (tier 2, numbers contradicts) [entity: The passage reports the global Covid-19 death toll, not the number of UK care home residents tested.]
```

## av-3365  gold=Refuted  pred=NEE (1.00)  edge=-

**Claim:** Flu shot is 2.4x more deadly than Covid-19.

- [P1] gold None, tier None: Q: How many deaths occured in the study wrote about on the package insert of Fluzone?
A: 1st study - No deaths were reported within 28
days post-vaccination. A total of 23 deaths were reported during Days 29 – 180 post-vaccination.

2nd study - A total of 167 deaths were reported within 6 to 8 month
- [P2] gold None, tier None: Q: What does the package insert say after the info on the deaths?
A: These data do not provide evidence for a causal relationship between deaths and vaccination with Fluzone High-Dose.
- [P3] gold None, tier None: Q: Where is Fluzone approved for use?
A: Approved in Canada.
- [P4] gold None, tier None: Q: Where is Fluzone approved for use?
A: Approved in the United States.
- [P5] gold None, tier None: Q: Have deaths occurred after vaccination in clinical trials of Fluzone?
A: Yes A total of 167 deaths were reported within 6 to 8 months post-vaccination: 83
(0.5%) among Fluzone High-Dose recipients and 84 (0.5%) among Fluzone recipients. A total of
6 deaths were reported within 30 days post-vaccin

**Cited:** []  **Error:** None

```
SC1 "The flu shot is 2.4 times more deadly than Covid-19." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 1) [comparator: The passage reports deaths observed among flu vaccine trial participants, with no comparison to Covid-19 and no attribution of those deaths to the vaccine. It gives no deadliness ratio.]; P2 not_applicable (tier 1) [comparator: The passage addresses whether deaths are causally linked to Fluzone High-Dose vaccination, with no comparison to Covid-19 deadliness.]; P3 irrelevant (tier 1) [metric: The passage only covers where Fluzone is approved. It says nothing about the flu shot's deadliness or any comparison with Covid-19.]; P4 irrelevant (tier 1) [metric: The passage covers only where Fluzone is approved. It says nothing about the deadliness of the flu shot compared with Covid-19.]; P5 not_applicable (tier 1) [comparator: Passage reports all-cause death rates among flu vaccine trial participants, not compared to Covid-19 and not stated as caused by the vaccine.]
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
SC1 "Raw manuka honey kills every bacteria scientists test it against." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 1) [metric: The passage says manuka honey inhibits all tested pathogens in vitro. Inhibiting growth is not the same as killing (bactericidal activity), and the passage does not specify raw honey.]; P2 not_applicable (tier 1) [entity: The passage speaks of honey in general, not raw manuka honey specifically, and does not say it kills every bacterium tested.]; P3 not_applicable (tier 1) [metric: The passage reports that MGO levels vary between honeys. It does not report the range of bacteria killed.]; P4 not_applicable (tier 2) [entity: The passage concerns registered therapeutic manuka honey, not raw manuka honey. It also notes that activity can differ between strains and species, and it never says the honey kills every bacterium tested.]; P5 not_applicable (tier 2) [quantity: The passage says only that manuka 'may inhibit' certain bacteria and notes limits on its activity. It does not address whether it kills every bacterium tested.]
SC2 "Raw manuka honey kills antibiotic-resistant superbugs." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 1) [condition: The passage refers generally to 'problematic bacterial pathogens' and never mentions antibiotic-resistant strains specifically. It also reports inhibition rather than killing.]; P2 irrelevant (tier 1) [condition: The passage does not mention antibiotic-resistant bacteria; it only discusses planktonic and biofilm bacteria.]; P3 irrelevant (tier 1) [condition: The passage does not mention antibiotic-resistant bacteria.]; P4 not_applicable (tier 2) [entity: The passage refers to therapeutic manuka honey, not raw manuka honey. It only alludes to antibiotics failing and does not explicitly state that the honey kills resistant superbugs.]; P5 irrelevant (tier 2) [condition: The passage does not mention antibiotic-resistant bacteria.]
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
SC1 "Wuhan was the first place where 5G was rolled out." -> NEE (0.52; S=0.00 R=0.48): P1 not_applicable (tier 2) [condition: The passage says Wuhan was one of several first 5G pilot cities in China. It does not say Wuhan was the single first place to roll out 5G, nor anything about a global first.]; P2 refutes (tier 2); P3 irrelevant (tier 2) [metric: The passage is about where the first human COVID-19 transmission occurred, not about where 5G was rolled out.]
```

## av-0340  gold=Conflicting  pred=Refuted (0.62)  edge=-

**Claim:** South Africa “has an established vaccine manufacturing capability”

- [P1] gold None, tier None: Q: Is South African president Ramaphosa correct about country’s ability to make vaccines?
A: South Africa has a history of producing human vaccines, though since the early 2000s it has not manufactured vaccines start to finish, largely due to cost.
The country has the expertise to develop vaccines, 
- [P2] gold None, tier None: Q: does the governemt have the capacity to produce vaccines
A: No but  is a public-private entity responsible for the government’s human vaccine procurement. It sources and provides vaccines as part of the government’s expanded programme on immunisation.
- [P3] gold irrelevant, tier None: Q: Has South Africa developed vaccines?
A: But there is only one locally developed human vaccine, The vaccine, developed by a team mostly from UCT, aimed to protect people against a strain of HIV. .

**Cited:** ['P1']  **Error:** None

```
SC1 "South Africa has an established vaccine manufacturing capability" -> Refuted (0.62; S=0.00 R=0.62): P1 refutes (tier 1); P2 not_applicable (tier 3) [entity: The passage addresses whether the government can produce vaccines. It says Biovac sources and procures vaccines but does not address South Africa's national manufacturing capability as a whole.]; P3 not_applicable (tier 1) [metric: The passage covers vaccine development (research and design), not established manufacturing capability.]
```

## av-1860  gold=Conflicting  pred=Refuted (0.52)  edge=-

**Claim:** Geckos carry pathogenic bacteria in their mouths which are very toxic to humans.

- [P1] gold None, tier None: Q: Are geckos harmful to humans?
A: Wild caught geckos may have different types of bacteria in their oral cavities than captive-hatched ones.

They can, however, carry potentially dangerous bacteria, protozoa or, rarely, a pathogenic fungus that can be transmitted to a human via a bite that puncture
- [P2] gold None, tier None: Q: Are geckos harmful to humans?
A: A dangerous Salmonella outbreak in 16 states has been linked to pet geckos, according to a new report by the U.S. Centers for Disease Control and Prevention.
- [P3] gold None, tier None: Q: Are geckos harmful to humans?
A: There are plenty of myths and superstitions around this creature and many people are scared of these creatures for no good reason. In-fact it is a timid and shy creature which is more scared of you than you are of it. It does not pose any threat to humans.

 H. fr

**Cited:** ['P3']  **Error:** None

```
SC1 "Geckos carry pathogenic bacteria in their mouths." -> NEE (0.40; S=0.60 R=0.44): P1 supports (tier 2); P2 not_applicable (tier 2) [metric: The passage links geckos to a Salmonella outbreak but does not say the bacteria are carried in their mouths.]; P3 refutes (tier 2)
SC2 "The pathogenic bacteria carried in geckos' mouths are very toxic to humans." -> Refuted (0.52; S=0.00 R=0.52): P1 not_applicable (tier 2); P2 not_applicable (tier 2) [other: The passage calls the Salmonella outbreak dangerous but says nothing about the bacteria being in gecko mouths or about their toxicity.]; P3 refutes (tier 2)
```

## av-0500  gold=Conflicting  pred=Supported (0.60)  edge=-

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
SC1 "Dexamethasone is a low-cost steroid." -> Supported (0.60; S=0.60 R=0.00): P1 irrelevant (tier 1) [metric: Passage does not mention the cost of dexamethasone.]; P2 supports (tier 1); P3 irrelevant (tier 2) [metric: The passage does not mention the cost of dexamethasone.]; P4 irrelevant (tier 4) [other: The passage gives only the claim date and says nothing about dexamethasone's cost.]; P5 irrelevant (tier 2) [other: The passage does not mention the cost of dexamethasone.]
SC2 "Dexamethasone is a life-saving drug for COVID-19 patients." -> Supported (0.92; S=0.92 R=0.00): P1 not_applicable (tier 1) [metric: Passage only says dexamethasone was one of six treatments tested; it reports no mortality or survival result.]; P2 supports (tier 1); P3 supports (tier 2); P4 irrelevant (tier 4) [other: The passage gives only the claim date and has no information on dexamethasone's effect on COVID-19 mortality.]; P5 not_applicable (tier 2) [entity: The passage says there is no proven cure for COVID-19 in general; it does not assess dexamethasone's effect on mortality.]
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
SC1 "Colon cancer is the third biggest cause of death around the world." -> Refuted (0.80; S=0.00 R=0.80): P1 not_applicable (tier 2) [metric: The passage reports how common bowel cancer is as a diagnosis (likely in the UK), not its rank as a cause of death worldwide.]; P2 not_applicable (tier 3) [metric: The passage ranks colon cancer among cancer killers only, not among all causes of death. It also does not specify a worldwide scope.]; P3 refutes (tier 1); P4 not_applicable (tier 2) [condition: The passage ranks colon and rectum cancers among the top 10 causes of death in high-income countries, not worldwide, and gives no specific third-place rank.]
```

## av-0024  gold=Conflicting  pred=Supported (0.89)  edge=-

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
SC1 "A study suggested that anxiety levels among young teenagers dropped during the coronavirus pandemic." -> Supported (0.89; S=0.89 R=0.00): P1 supports (tier 2); P2 supports (tier 2); P3 irrelevant (tier 1) [metric: The passage only says that some study has not been peer reviewed. It says nothing about anxiety levels among young teenagers during the pandemic.]
```

## av-1122  gold=NEE  pred=Refuted (0.56)  edge=-

**Claim:** Coronavirus Vaccine has been created in Israel

- [P1] gold None, tier None: Q: What does the World Health Organisation say about the creation of a coronavirus vaccine?
A: Many potential vaccines for COVID-19 are being studied, and several large clinical trials may report results later this year. If a vaccine is proven safe and effective, it must be approved by national regu
- [P2] gold None, tier None: Q: We're the scientists in isreal working towards producing a vaccine
A: Yes In February 27 2020, a post was released saying the scientists were working on a vaccine but no reports has been released to know they were successful
- [P3] gold irrelevant, tier None: Q: What is Covid 19?
A: COVID-19 is a new strain of coronavirus that has not been previously identified in humans.

**Cited:** ['P2']  **Error:** None

```
SC1 "A coronavirus vaccine has been created in Israel." -> Refuted (0.56; S=0.00 R=0.56): P1 not_applicable (tier 1) [entity: The passage covers global vaccine development in general and does not mention Israel or any Israeli vaccine.]; P2 refutes (tier 2); P3 irrelevant (tier 1) [other: Passage only defines COVID-19; no mention of vaccines or Israel.]
```

## av-0821  gold=NEE  pred=Refuted (0.80)  edge=-

**Claim:** Probability of Coronavirus could reduce from 70% to 1.5% if the COVID-19 carrier and a healthy person are both wearing masks.

- [P1] gold None, tier None: Q: When should one wear a mask
A: “In the light of evolving evidence, the World Health Organization advises governments to encourage the general public to wear masks where there is widespread Covid-19 transmission and physical distancing is difficult, such as on public transport, in shops or in othe
- [P2] gold None, tier None: Q: Is there any data that gives a percentage figure for the efficacy of masks?
A: “CDC can’t confirm the accuracy of the numbers reflected in this image. Currently we are not finding any data that can quantify risk reduction from the use of masks”, a CDC spokesperson told Reuters.
- [P3] gold None, tier None: Q: Is there any data that gives a percentage figure for the efficacy of masks?
A: Overall, the evidence suggests there may be a small benefit to wearing some kind of face covering. They do seem to prevent sick people from spreading the virus, but the evidence is weak and inconsistent, says Hunter.

**Cited:** ['P2', 'P3']  **Error:** None

```
SC1 "The probability of coronavirus transmission could reduce from 70% to 1.5% if both the COVID-19 carrier and a healthy person are wearing masks." -> Refuted (0.80; S=0.00 R=0.80): P1 not_applicable (tier 2) [metric: The passage gives WHO advice on when the public should wear masks. It reports no transmission probabilities and nothing on reduction from 70% to 1.5%.]; P2 refutes (tier 2); P3 refutes (tier 2)
```
