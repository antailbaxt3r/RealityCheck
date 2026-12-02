# Errors: S2-7b

## av-1150  gold=Supported  pred=NEE (0.82)  edge=-

**Claim:** There have been no deaths from the novel coronavirus in South Africa (as of March 12, 2020)

- [P1] gold None, tier None: Q: were there any death in the province as of march 12th
A: No there was no death and even the news of a family of 3 dying because of the virus was fake
- [P2] gold None, tier None: Q: How many cases of Covid 19 had South Africa reported by March 12 2020?
A: A total of 17 positive covid  cases as of March 12.
- [P3] gold None, tier None: Q: When was South Africa's first confirmed covid death?
A: The first death from the disease was reported on 27 March 2020.

**Cited:** []  **Error:** None

```
SC1 "There have been no deaths from the novel coronavirus in South Africa (as of March 12, 2020)" -> NEE (0.82; S=0.00 R=0.18): P1 refutes (tier 4); P2 irrelevant (tier 4) [entity: The passage discusses the number of cases in South Africa, not deaths.]; P3 irrelevant (tier 3) [time: The passage discusses the timing of the first death, which is not relevant to the claim about the absence of deaths by March 12, 2020.]
```

## av-2079  gold=Supported  pred=Conflicting (0.80)  edge=-

**Claim:** 25% of drug users in Nigeria are women

- [P1] gold None, tier None: Q: How many Nigerian drug users are women?
A: Among every 4 drug users in Nigeria, 1 is a woman.
- [P2] gold None, tier None: Q: How many Nigerians use drugs?
A: The 2019  prevalence of any drug use is
estimated at 14.4 per cent, corresponding to 14.3 million people
- [P3] gold irrelevant, tier None: Q: Is there significant vaccine research in Nigeria?
A: Nigeria relies on imported active pharmaceutical ingredients as well as equipment used in drug manufacturing.

**Cited:** ['P1', 'P2']  **Error:** None

```
SC1 "25% of drug users in Nigeria are women" -> Conflicting (0.80; S=0.95 R=0.80): P1 supports (tier 1, numbers match); P2 refutes (tier 1, numbers contradicts) [quantity: The passage provides a different percentage (14.4%) compared to the sub-claim's 25%.]; P3 irrelevant (tier 3)
```

## av-2486  gold=Supported  pred=Conflicting (0.95)  edge=-

**Claim:** MMR Vaccine does not causes autism in Children.

- [P1] gold None, tier None: Q: Is there any data showing that vaccines can increase the risk of autism?
A: The claim began with a 1998 study published in the Lancet, a British medical journal. The article has since been retracted. The study was led by gastroenterologist Andrew Wakefield, MD. It claimed that, in an examination 
- [P2] gold None, tier None: Q: What does recent research show?
A: A massive 10-year study of more than 600,000 children has again confirmed that vaccines do not cause autism.

Published in the Annals of Medicine in March 2019, it found there was no link between kids being given the vaccine against the childhood diseases of mea
- [P3] gold irrelevant, tier None: Q: What is the rate of deaths caused by MMR vaccine?
A: There is no evidence that MMR vaccine causes death

**Cited:** ['P1', 'P2']  **Error:** None

```
SC1 "MMR Vaccine does not cause autism in children." -> Conflicting (0.95; S=0.95 R=0.95): P1 refutes (tier 1); P2 supports (tier 1); P3 not_applicable (tier 1) [metric: The passage discusses death, not autism.]
```

## av-0231  gold=Supported  pred=NEE (0.64)  edge=-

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
SC1 "US healthcare workers still don't have enough PPE during the COVID-19 pandemic" -> NEE (0.64; S=0.36 R=0.00): P1 irrelevant (tier 4) [metric: The passage does not discuss the amount of PPE, but rather defines what PPE is.]; P2 irrelevant (tier 3) [entity: The passage discusses the regulation of PPE, not the amount of PPE available to healthcare workers.]; P3 irrelevant (tier 4) [entity: The passage does not discuss the amount of PPE available to US healthcare workers, but rather the types of PPE required for those caring for people with COVID-19.]; P4 irrelevant (tier 4) [entity: The passage does not discuss the amount of PPE available to US healthcare workers, but rather defines what PPE consists of.]; P5 supports (tier 3)
```

## av-2860  gold=Supported  pred=NEE (0.43)  edge=-

**Claim:** Around 8 crore of India's children have been given the Measles Rubella (MR) vaccination, which was launched in India in February 2017.

- [P1] gold None, tier None: Q: When was the Measles Rubella (MR) vaccination, launched in India?
A: from August 2017 with the aim to eliminate measles and control rubella/congenital rubella syndrome (CRS) by 2020.
- [P2] gold None, tier None: Q: When was the claim about administered vaccine doses made?
A: 01/05/2018
- [P3] gold None, tier None: Q: How many doses of the vaccine in the claim had been given by 2018?
A: The Measles-Rubella campaign started from February 2017 and has been rolled out in 21 states/UTs by July, 2018, covering nearly 9.2 crore children
- [P4] gold None, tier None: Q: How many doses of the Measles-Rubella vaccine # had been given by 2018?
A: nearly 9.2 crore (More than mentioned in the claim but the claim does say "Around"

**Cited:** []  **Error:** None

```
SC1 "Around 8 crore of India's children have been given the Measles Rubella (MR) vaccination." -> NEE (0.71; S=0.29 R=0.00): P1 not_applicable (tier 3, numbers match) [time: The passage does not provide the number of children vaccinated as of 2018-05-01, but rather gives information about the launch date of the vaccination.]; P2 supports (tier 4, numbers match); P3 not_applicable (tier 4, numbers match) [time: The passage provides the number of vaccinated children as of July 2018, which is different from the claim's date of May 2018.]; P4 supports (tier 4, numbers match) [quantity: The passage states 'nearly 9.2 crore', which is different from the claimed 'around 8 crore'.]
SC2 "The Measles Rubella (MR) vaccination was launched in India in February 2017." -> NEE (0.43; S=0.57 R=0.00): P1 supports (tier 3, numbers match) [quantity: The passage states the launch date as August 2017, while the sub-claim states February 2017.]; P2 supports (tier 4, numbers match); P3 supports (tier 4, numbers match); P4 supports (tier 4, numbers match)
```

## av-3414  gold=Supported  pred=Refuted (0.90)  edge=-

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

**Cited:** ['P4']  **Error:** None

```
SC1 "US state of Georgia has “almost 100,000 more COVID-19 cases, almost twice as many deaths and almost 600 more nursing home deaths than North Carolina, US." -> Refuted (0.90; S=0.00 R=0.90): P1 irrelevant (tier 3) [time: The passage discusses a debate held on 14/10/2020, not the claim's date of 2020-09-14.]; P2 not_applicable (tier 1) [quantity: The passage provides the total number of deaths in Georgia, but does not compare it to North Carolina or provide a specific quantity for deaths.]; P3 not_applicable (tier 1); P4 refutes (tier 1); P5 irrelevant (tier 1) [entity: The passage does not compare Georgia to North Carolina, but provides the number of cases in Georgia.]
```

## av-0833  gold=Supported  pred=NEE (0.84)  edge=-

**Claim:** No Covid-19 patients in the United States have been denied a ventilator.

- [P1] gold None, tier None: Q: Was there a ventilator shortage in the USA for covid-19 patients?
A: On April 6, Cuomo said his state had not "lost anyone because we didn't have a bed or we didn't have a ventilator.".
- [P2] gold None, tier None: Q: How many ventilators were available vs people admitted with Covid-19?
A: Around 50% of total ventilators ended up being in use.
- [P3] gold irrelevant, tier None: Q: How many deaths has there been from Covid-19 in United States?
A: 572,200

**Cited:** []  **Error:** None

```
SC1 "No Covid-19 patients in the United States have been denied a ventilator." -> NEE (0.84; S=0.16 R=0.00): P1 supports (tier 4, numbers match); P2 irrelevant (tier 1, numbers match) [metric: The passage discusses the usage of ventilators, not the denial of ventilators.]; P3 irrelevant (tier 4) [entity: The passage discusses the number of deaths from COVID-19 in the United States, not ventilator denials.]
```

## av-1057  gold=Supported  pred=NEE (0.84)  edge=-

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
SC1 "The World Health Organization's director-general, Tedros Adhanom Ghebreyesus, overstated the COVID-19 fatality rate." -> NEE (0.84; S=0.00 R=0.16): P1 refutes (tier 4); P2 irrelevant (tier 4) [entity: The passage does not discuss the World Health Organization's director-general or the fatality rate of COVID-19.]; P3 irrelevant (tier 1)
```

## av-3437  gold=Supported  pred=Refuted (0.95)  edge=-

**Claim:** CDC announces that ordinary (non-N95) masks (which most people are wearing) will do nothing to protect you against wildfire smoke because they do not catch small particles

- [P1] gold None, tier None: Q: Do non N-95 type  face masks offer any protection to lungs form wildfire type smoke?
A: Cloth masks that are used to slow the spread of COVID-19 by blocking respiratory droplets offer little protection against wildfire smoke. They do not catch small, harmful particles in smoke that can harm your 
- [P2] gold None, tier None: Q: Will a cloth mask protect your lungs from wildfire smoke inhalation?
A: Cloth masks will not protect you from wildfire smoke.
- [P3] gold irrelevant, tier None: Q: What is the CDC's advice concerning the wearing of face masks?
A: CDC recommends that people wear masks in public settings, at events and gatherings, and anywhere they will be around other people.

**Cited:** ['P2']  **Error:** None

```
SC1 "CDC announces that ordinary (non-N95) masks (which most people are wearing) will do nothing to protect you against wildfire smoke because they do not catch small particles" -> Refuted (0.95; S=0.00 R=0.95): P1 not_applicable (tier 1) [entity: The passage discusses cloth masks, while the sub-claim mentions non-N95 type face masks.]; P2 refutes (tier 1); P3 irrelevant (tier 1) [entity: The passage does not discuss the effectiveness of masks against wildfire smoke or their ability to catch small particles.]
```

## av-0062  gold=Supported  pred=NEE (0.64)  edge=-

**Claim:** Israel has developed super-quick saliva test for COVID-19.

- [P1] gold None, tier None: Q: Have Israel developed a saliva test for COVID-19?
A: Yes although still in testing phase. 

1-second Covid spit test shown 95% accurate so far
Newsight’s spectral technology, currently being tried on patients at Sheba Medical Center, could revolutionize SARS-CoV-2 testing across the world.
- [P2] gold None, tier None: Q: Has Israel developed a super-quick saliva test for COVID-19?
A: Yes. The claim does not ask whether the test is licensed, reviewed, in production or accurate. It merely states that a quick test has been developed. It has and is under review.
- [P3] gold irrelevant, tier None: Q: What is the name of the vaccine Russia has developed to fight COVID-19?
A: Sputnik V

**Cited:** []  **Error:** None

```
SC1 "Israel has developed a saliva test for COVID-19." -> NEE (0.64; S=0.36 R=0.00): P1 supports (tier 3); P2 supports (tier 3); P3 not_applicable (tier 2)
SC2 "The test is super-quick." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 3) [quantity: The passage states the test is 1 second, while the sub-claim states it is 'super-quick'.]; P2 not_applicable (tier 3) [quantity: The passage states the test is 1 second, while the sub-claim states 'super-quick'.]; P3 irrelevant (tier 2) [metric: The passage does not discuss the speed of any test.]
```

## av-1822  gold=Supported  pred=NEE (1.00)  edge=-

**Claim:** The UK has lost its measles free status just three years after the virus was eliminated.

- [P1] gold None, tier None: Q: Did the WHO ever announce that the UK had eliminated the measles virus
A: The WHO listed the UK among 42 other countries that had eliminated the virus s of 2016
- [P2] gold None, tier None: Q: Does "eliminated" mean that there were no cases of the measles virus in the year it was declared
A: WHO defines measles elimination as the absence of circulating measles, in the presence of high vaccine coverage, along with good systems to identify cases of the disease. In countries that have eli
- [P3] gold None, tier None: Q: Has the WHO removed the UK from the list of countries that were measles free
A: In 2019, WHO determined that the UK could no longer be consider as ‘eliminated’ and that transmission of measles had been re-established.

**Cited:** []  **Error:** None

```
SC1 "The UK has lost its measles free status just three years after the virus was eliminated." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 1) [entity: The passage discusses the WHO's list of countries that have eliminated measles, but does not mention the UK losing its measles-free status.]; P2 not_applicable (tier 1) [metric: The passage discusses the definition of measles elimination by WHO, which is not the same as the claim's metric of 'lost its measles free status'.]; P3 not_applicable (tier 1)
```

## av-1451  gold=Supported  pred=Refuted (0.72)  edge=-

**Claim:** Over the past two years, climate and weather disaster damage has cost the U.S. over $400 billion.

- [P1] gold None, tier None: Q: What was the  cost of climate damage to the U.S in 2017?
A: 2017 was the costliest year on record for natural disasters in the United States, with a price tag of at least $306 billion.
- [P2] gold None, tier None: Q: What was the  cost of climate damage to the U.S in 2018?
A: wildfires push 2018 disaster costs to $91 billion
- [P3] gold irrelevant, tier None: Q: Has there been any testing of 5G on humans?
A: Yes There has been research on exposure to radio frequencies over the years.

**Cited:** ['P2']  **Error:** None

```
SC1 "Over the past two years, climate and weather disaster damage has cost the U.S. over $400 billion." -> Refuted (0.72; S=0.00 R=0.72): P1 not_applicable (tier 2, numbers contradicts) [time: The passage discusses the cost in 2017, while the sub-claim refers to the past two years ending on 2019-12-10.]; P2 refutes (tier 2, numbers contradicts) [quantity: The passage provides the cost for 2018, not over the past two years as claimed.]; P3 irrelevant (tier 1)
```

## av-0760  gold=Refuted  pred=NEE (1.00)  edge=-

**Claim:** flu vaccines make people more vulnerable to infections

- [P1] gold None, tier None: Q: What study is being referenced here?
A: The mentioned studies do not exist, but weakness is listed as a side effect of the flu vaccination, but such life threatening side effects are rare.
- [P2] gold None, tier None: Q: Does the flu vaccine actually work to prevent flu?
A: the CDC says that influenza vaccines make people stronger by cutting the risk of flu illness by between 40 and 60 percent.
- [P3] gold irrelevant, tier None: Q: How fatal is seasonal flu?
A: Seasonal flu kills about 0.1% of infected people, depending on the strain.

**Cited:** []  **Error:** None

```
SC1 "Flu vaccines make people more vulnerable to infections." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 1) [metric: The passage discusses side effects and weakness as a rare occurrence, not the vulnerability to infections metric.]; P2 not_applicable (tier 1) [quantity: The passage states that vaccines make people less vulnerable to flu illness, which is the opposite of the claim.]; P3 irrelevant (tier 2) [metric: The passage discusses the fatality rate of seasonal flu, not the vulnerability to infections.]
```

## av-1289  gold=Refuted  pred=NEE (1.00)  edge=-

**Claim:** World Health Organisation reports 340,000 people infected with Coronavirus in China.

- [P1] gold None, tier None: Q: When was this claim made?
A: 31/01/2020
- [P2] gold None, tier None: Q: How many cases of coronavirus had been confirmed on 31/01/2020?
A: 17,391as of 03/02/2020
- [P3] gold None, tier None: Q: How many cases of Coronavirus were confirmed in China as of 31/01/2020?
A: 17,238 as of 03/02/2020

**Cited:** []  **Error:** None

```
SC1 "World Health Organisation reports 340,000 people infected with Coronavirus in China." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 4) [time: The passage mentions the date 31/01/2020, which is the same as the claim date, but does not provide the exact date format used in the claim (2020-01-31).]; P2 not_applicable (tier 1, numbers contradicts) [time: The passage provides the number of cases as of February 3, 2020, not January 31, 2020.]; P3 not_applicable (tier 1, numbers contradicts) [time: The passage provides the number of cases as of 31/01/2020, but the sub-claim asks for the number as of 31/01/2020, which is the same date. However, the passage gives the number as of 03/02/2020.]
```

## av-0812  gold=Refuted  pred=NEE (1.00)  edge=-

**Claim:** A virus simply does not exist.

- [P1] gold None, tier None: Q: What is a virus?
A: A virus is an infectious agent of small size and simple composition that can multiply only in living cells of animals, plants, or bacteria.
- [P2] gold None, tier None: Q: When were viruses discovered?
A: The earliest indications of the biological nature of viruses came from studies in 1892 by the Russian scientist Dmitry I. Ivanovsky and in 1898 by the Dutch scientist Martinus W. Beijerinck.
- [P3] gold irrelevant, tier None: Q: How long does corona virus last in the air?
A: Upto 3 hours.

**Cited:** []  **Error:** None

```
SC1 "A virus simply does not exist." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 2); P2 irrelevant (tier 2) [entity: The passage discusses the discovery of viruses, not their existence.]; P3 irrelevant (tier 1)
```

## av-3248  gold=Refuted  pred=NEE (0.84)  edge=-

**Claim:** Dr. Ebeneezer, a medical doctor and a herbal practitioner at the Amuzu Hospital has instructed men to have sex at least 21 times a month to avoid prostate cancer.

- [P1] gold None, tier None: Q: Who is Dr Ebeneezer?
A: The original article claims Ebeneezer is a medical doctor and a herbal practitioner at the Amuzu Hospital
- [P2] gold None, tier None: Q: Is amount of sex or ejaculation linked to prostate cancer?
A: Yes Evidence suggests that ejaculation frequency may be inversely related to the risk of prostate cancer (PCa), a disease for which few modifiable risk factors have been identified.
- [P3] gold None, tier None: Q: Did the study conclude or recommend that men have sex/ejaculate 21 times per month?
A: No That was not their conclusion, only that more frequent ejaculation is associated with lower risk of prostate cancer.

**Cited:** []  **Error:** None

```
SC1 "Dr. Ebeneezer, a medical doctor and a herbal practitioner at the Amuzu Hospital has instructed men to have sex at least 21 times a month to avoid prostate cancer." -> NEE (0.84; S=0.16 R=0.00): P1 supports (tier 4); P2 irrelevant (tier 1) [entity: The passage discusses the link between sex or ejaculation frequency and prostate cancer risk, not the specific advice of Dr. Ebeneezer.]; P3 not_applicable (tier 1) [quantity: The passage states that the study found an association between more frequent ejaculation and lower risk of prostate cancer, but did not recommend or conclude that men should have sex 21 times per month.]
```

## av-2517  gold=Refuted  pred=NEE (1.00)  edge=-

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
SC1 "Cancer is Candida or Fungus." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 1) [entity: The passage defines cancer in general terms, not in relation to Candida or fungi.]; P2 not_applicable (tier 1); P3 irrelevant (tier 1) [entity: The passage discusses the total number of cancer cases in Nigeria in 2020, not the claim about cancer being Candida or Fungus.]
```

## av-2419  gold=Refuted  pred=NEE (1.00)  edge=-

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
SC1 "US drug prices declined in 2018." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 1) [quantity: The passage reports a price increase, while the sub-claim states a decline.]; P2 not_applicable (tier 1) [metric: The passage discusses the change in the prescription drug consumer price index, while the sub-claim is about overall drug prices.]; P3 not_applicable (tier 1) [time: The passage discusses a change in the prescription drug consumer price index for February 2017, while the sub-claim is about drug prices in 2018.]; P4 not_applicable (tier 1) [time: The passage discusses a change in the prescription drug consumer price index for February 2017, while the sub-claim is about drug prices in 2018.]; P5 not_applicable (tier 2) [entity: The passage discusses brand-name prescription drug prices, while the sub-claim is about US drug prices in general.]
SC2 "This was the first time US drug prices declined in 46 years." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 1) [quantity: The passage reports a price increase, while the sub-claim states a decline.]; P2 not_applicable (tier 1) [metric: The passage discusses the change in the prescription drug consumer price index, while the sub-claim is about overall drug prices.]; P3 not_applicable (tier 1) [time: The passage discusses a change in the prescription drug consumer price index for February 2017, while the sub-claim is about drug prices in 2018.]; P4 not_applicable (tier 1) [time: The passage discusses a change in the prescription drug consumer price index for February 2017, while the sub-claim is about drug prices in 2018.]; P5 not_applicable (tier 2) [entity: The passage discusses brand-name prescription drug prices, while the sub-claim is about US drug prices in general.]
```

## av-0380  gold=Refuted  pred=NEE (0.82)  edge=-

**Claim:** Tata Motors has come up with a new electric car called EVision, which can run up to 1,000 kms on being charged once and the battery has a 10-year warranty.

- [P1] gold None, tier None: Q: When did TATA announce the new EVision electric car
A: Tata EVision concept electric car was showcased at the 2018 Geneva Motor Show and still remains a concept car with no official announcement about its production future
- [P2] gold None, tier None: Q: Has TATA released a car that is fully electric and can go 1000kms in one charge and has a battery life warranty of 10 years
A: Suresh Rangarajan, Head of Corporate Communications at Tata Motors, on a Linkedin post said “fake news that has been travelling far and wide – no such announcements made 
- [P3] gold None, tier None: Q: Is there a working example of the Tata Evision?
A: Tata EVision concept electric car was showcased at the 2018 Geneva Motor Show and still remains a concept car with no official announcement about its production future.

**Cited:** []  **Error:** None

```
SC1 "Tata Motors has released a new electric car called EVision." -> NEE (0.82; S=0.00 R=0.18): P1 not_applicable (tier 3) [entity: The passage discusses a concept car, not a new production car as claimed.]; P2 refutes (tier 4); P3 irrelevant (tier 4) [entity: The passage discusses the Tata EVision as a concept car, not a released product.]
SC2 "The EVision can run up to 1,000 kilometers on a single charge." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 3) [entity: The passage discusses a concept car, not a new production car as claimed.]; P2 not_applicable (tier 4) [quantity: The passage does not provide any range information for the EVision.]; P3 irrelevant (tier 4, numbers match) [metric: The passage does not discuss the range of the EVision.]
SC3 "The EVision has a 10-year warranty on its battery." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 3) [entity: The passage discusses a concept car, not a new production car as claimed.]; P2 not_applicable (tier 4) [quantity: The passage does not provide any warranty information for the EVision.]; P3 irrelevant (tier 4, numbers match) [metric: The passage does not discuss the warranty of the EVision.]
```

## av-3487  gold=Refuted  pred=NEE (1.00)  edge=-

**Claim:** The U.S. Centers for Disease Control and Prevention fraudulently add deaths from poisoning, trauma, and unintentional injury to their tally of COVID-19 deaths.

- [P1] gold None, tier None: Q: Did other illnesses show on death certificates of people who had died with / of Covid?
A: Yes There are lots of rules for how and when to add different illnesses onto death certificates, depending on whether the patient died of or with something, and whether this comorbidity exacerbated, in this 
- [P2] gold None, tier None: Q: Is it clear in the process of  documenting a death whether Covid was a likely cause of death or a comorbidity?
A: “When the evidence tells you that COVID-19 was the likely cause of death then you should report it as the likely cause of death, whether you have a lab test or not. And medical examin
- [P3] gold None, tier None: Q: Have Covid deaths statistics been inflated?
A: "I don’t think in any case are we over-estimating the deaths due to COVID-19. I think most likely we’re underestimating and in some cases we may be underestimating by a lot"

**Cited:** []  **Error:** None

```
SC1 "The U.S. Centers for Disease Control and Prevention fraudulently add deaths from poisoning, trauma, and unintentional injury to their tally of COVID-19 deaths." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 1) [entity: The passage discusses the rules for adding other illnesses to death certificates, not about fraudulent addition of deaths from poisoning, trauma, and unintentional injury to the tally of COVID-19 deaths.]; P2 irrelevant (tier 2) [entity: The passage discusses the process of determining the cause of death, not the fraudulent addition of deaths from other causes to the COVID-19 tally.]; P3 irrelevant (tier 2) [entity: The passage does not discuss the CDC adding deaths from poisoning, trauma, and unintentional injury to their tally of COVID-19 deaths. Instead, it discusses the accuracy of the reported deaths.]
```

## av-0951  gold=Refuted  pred=NEE (1.00)  edge=-

**Claim:** The WHO published a 4step lockdown procedure that countries need to follow to control Coronavirus.

- [P1] gold None, tier None: Q: Did the Indian government have any comments on this claim?
A: The Cabinet secretary Rajiv Gauba commented -I’m surprised to see such reports, there is no such plan of extending the lockdown: Cabinet Secretary Rajiv Gauba on reports of extending #CoronavirusLockdown (file pic) pic.twitter.com/xYuo
- [P2] gold None, tier None: Q: Did WHO publish this lockdown procedure?
A: No, Nothing found
- [P3] gold irrelevant, tier None: Q: Has WHO addressed claims about coronavirus remedies?
A: Yes WHO has published myth-busters.

**Cited:** []  **Error:** None

```
SC1 "The WHO published a 4-step lockdown procedure." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 4, numbers match) [entity: The passage does not discuss the WHO publishing a 4-step lockdown procedure.]; P2 irrelevant (tier 2); P3 irrelevant (tier 1) [quantity: The passage does not mention a 4-step lockdown procedure.]
SC2 "Countries need to follow the 4-step lockdown procedure to control Coronavirus." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 4) [entity: The passage does not discuss the need for countries to follow a 4-step lockdown procedure.]; P2 irrelevant (tier 2); P3 irrelevant (tier 1) [quantity: The passage does not mention a 4-step lockdown procedure.]
```

## av-1074  gold=Refuted  pred=NEE (0.84)  edge=-

**Claim:** A charitable hospital in Pakistan charged patients for novel coronavirus tests

- [P1] gold None, tier None: Q: Which hospital is alleged to have done this?
A: Shaukat Khanum Memorial Cancer Hospital and Research Centre
- [P2] gold None, tier None: Q: Did the Shaukat Khanum Memorial Cancer Hospital and Research Centre charge people for free tests?
A: No They have denied the claims.
- [P3] gold irrelevant, tier None: Q: When did Richard A Rothschild file a patent for novel coronavirus tests?
A: May 2020

**Cited:** []  **Error:** None

```
SC1 "A charitable hospital in Pakistan charged patients for novel coronavirus tests" -> NEE (0.84; S=0.16 R=0.00): P1 supports (tier 4); P2 not_applicable (tier 4) [entity: The passage refers to a different hospital (Shaukat Khanum Memorial Cancer Hospital and Research Centre) rather than the entity in the sub-claim (a charitable hospital in Pakistan).]; P3 irrelevant (tier 4)
```

## av-0932  gold=Refuted  pred=NEE (1.00)  edge=-

**Claim:** Consuming ewedu will cure COVID-19.

- [P1] gold None, tier None: Q: What is Ewedu?
A: Ewedu leaves, (Corchorus olitorius) Jute leaf, popularly called ewedu among the Yoruba, ahinghara in Igbo and rama in Hausa, is a popular vegetable in West Africa.
- [P2] gold None, tier None: Q: What does it contain that is claimed to help coronovirus?
A: the ewedu leaves, botanically called ‘corchorus olitorius’, contain flavonoid that helps zinc to enter into the virus-infected cell and prevents the reproduction mechanism of its RNA genetic material to stop the virus from reproducing i
- [P3] gold None, tier None: Q: Is this special to Ewedu?
A: zinc, as a micronutrient, is not peculiar to Ewedu alone, there are other leaves or food with zinc. So, Coronavirus disease cure is not just by the micronutrient, rather, it has to do with claims that have been scientifically proven. 

Miss Ugochukwu noted that other 

**Cited:** []  **Error:** None

```
SC1 "Ewedu will cure COVID-19." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 4) [entity: The passage does not discuss the claim about Ewedu curing COVID-19; instead, it provides a general description of what Ewedu is.]; P2 not_applicable (tier 4) [metric: The passage states that ewedu leaves help prevent the virus from reproducing, not that they cure the disease.]; P3 irrelevant (tier 4) [entity: The passage discusses zinc and other sources of nutrients, not specifically ewedu.]
```

## av-0196  gold=Refuted  pred=NEE (0.52)  edge=-

**Claim:** COVID-19 cases in the Baranguay UP campus increased due to the SONAgkaisa rally held there on July 27 2020.

- [P1] gold None, tier None: Q: When was the rally held?
A: July 27
- [P2] gold None, tier None: Q: When did the claim say the people were testing positive for Covid?
A: 28th July, just one day after the rally.
- [P3] gold None, tier None: Q: What is the incubation (the time it takes for symptoms to appear after catching the disease) ?
A: 1 to 12.5 days
- [P4] gold None, tier None: Q: How long does it take before an infected COVID-19 patients test positive and shows symptoms
A: The incubation period (time from exposure to the development of symptoms) of the virus is estimated to be between 2 and 14 days based on the following sources:

The World Health Organization (WHO) repor
- [P5] gold None, tier None: Q: When was this rally held
A: July 27th, 2020

**Cited:** []  **Error:** None

```
SC1 "The number of COVID-19 cases in the Baranguay UP campus increased after the SONAgkaisa rally." -> NEE (0.84; S=0.16 R=0.00): P1 not_applicable (tier 3); P2 supports (tier 4); P3 irrelevant (tier 2) [metric: The passage discusses incubation period, not the number of cases.]; P4 irrelevant (tier 4) [metric: The passage does not discuss the number of cases, but rather the incubation period of the virus.]; P5 not_applicable (tier 3)
SC2 "The SONAgkaisa rally was held on July 27, 2020 at the Baranguay UP campus." -> NEE (0.52; S=0.48 R=0.00): P1 supports (tier 3); P2 supports (tier 4); P3 irrelevant (tier 2) [metric: The passage discusses incubation period, not the rally details.]; P4 irrelevant (tier 4) [metric: The passage does not discuss the rally or its location, but rather the incubation period of the virus.]; P5 supports (tier 3)
```

## av-0946  gold=Refuted  pred=NEE (0.82)  edge=-

**Claim:** Data from a Philippine General Hospital claims that there is a correlation between grocery shopping and COVID-19

- [P1] gold None, tier None: Q: Can grocery shopping increase transmission of COVID-19?
A: Yes The US Centers for Disease Control and Prevention (CDC) states in a fact sheet: “The virus is thought to spread mainly from person-to-person… It may be possible that a person can get COVID-19 by touching a surface or object that has t
- [P2] gold None, tier None: Q: Did the Philippine General Hospital claim that there is a correlation between grocery shopping and COVID-19?
A: No In a statement posted on Facebook on April 4, 2020, the hospital said: “There is no such observed trend with our admitted COVID-19 (+) patients acquiring the illness from groceries.
- [P3] gold None, tier None: Q: What did the Philippine General Hospital say about this claim
A: They said that there was no such correlation between their COVID-19 patients and grocery shopping

**Cited:** []  **Error:** None

```
SC1 "A study or report from the Philippine General Hospital claims there is a correlation between grocery shopping and COVID-19." -> NEE (0.82; S=0.00 R=0.18): P1 not_applicable (tier 1) [metric: The metric in the sub-claim is 'correlation', while the passage discusses 'transmission'.]; P2 not_applicable (tier 4); P3 refutes (tier 4)
```

## av-0471  gold=Refuted  pred=NEE (0.59)  edge=-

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
SC1 "The son of the founder of Vijaya Hospital died of COVID-19." -> NEE (0.59; S=0.41 R=0.00): P1 supports (tier 3, numbers match); P2 not_applicable (tier 3, numbers match) [entity: The entity in the sub-claim is 'The son of the founder of Vijaya Hospital', while the passage mentions 'Sarath Reddy, son of B. Viswanatha Reddy and grandson of B. Nagi Reddy'.]; P3 supports (tier 4); P4 irrelevant (tier 3) [entity: The passage does not discuss the son of the founder of Vijaya Hospital or his cause of death.]
```

## av-1365  gold=Refuted  pred=NEE (1.00)  edge=-

**Claim:** Nigeria’s cancer cases are about 15% of all cases in West Africa.

- [P1] gold None, tier None: Q: What is the total number of cancer cases in Nigeria in 2020?
A: Total: 233 911
- [P2] gold None, tier None: Q: What is the total number of cancer cases in West Africa in 2020?
A: Total 247 611
- [P3] gold None, tier None: Q: Is 233 911 15% of 247 611?
A: No Using a calculator says that this is not 15%

**Cited:** []  **Error:** None

```
SC1 "Nigeria’s cancer cases are about 15% of all cases in West Africa." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 1); P2 not_applicable (tier 1); P3 irrelevant (tier 4) [quantity: The passage does not provide the actual numbers for Nigeria and West Africa, but instead checks if a hypothetical number (233,911) is 15% of another hypothetical number (247,611), which it is not. This is not relevant to the claim's statement about the actual percentage of cancer cases in Nigeria compared to West Africa.]
```

## av-1039  gold=Refuted  pred=NEE (1.00)  edge=-

**Claim:** Chloroquine, a Covid-19 drug, would be made available 'almost immediately.'

- [P1] gold None, tier None: Q: Has chloroquine been approved for use in treating Covid-19?
A: No The FDA has been working closely with other government agencies and academic centers that are investigating the use of the drug chloroquine, which is already approved for treating malaria, lupus and rheumatoid arthritis, to determi
- [P2] gold None, tier None: Q: Has a timeline been established as to when this drug may be available for use treating Covid-19?
A: FDA Commissioner Stephen Hahn, speaking after the president, said the FDA is considering giving chloroquine to larger populations of coronavirus patients as part of an “expanded use” testing progra
- [P3] gold irrelevant, tier None: Q: What Japanese-made drug allegedly works against COVID-19?
A: Avigan, also known as Favipiravir.

**Cited:** []  **Error:** None

```
SC1 "Chloroquine, a Covid-19 drug, would be made available 'almost immediately.'" -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 1); P2 not_applicable (tier 2) [time: The passage does not provide a specific timeline for availability, only that it would be part of an expanded use testing program.]; P3 irrelevant (tier 2) [entity: The passage discusses Avigan, not Chloroquine.]
```

## av-0769  gold=Refuted  pred=NEE (0.64)  edge=-

**Claim:** FDA Approved Remdesivir As A Treatment For Coronavirus.

- [P1] gold None, tier None: Q: When was this claim made?
A: 05/05/2020
- [P2] gold None, tier None: Q: Has the US FDA approved Remdesivir for the treatment of Covid-19?
A: No The United States FDA has made Veklury (remdesivir) available under an emergency access mechanism called an EUA.
The EUA is supported by a Secretary of Health and Human Service (HHS) declaration that circumstances exist
to ju
- [P3] gold None, tier None: Q: Has the US FDA approved Remdesivir for the treatment of Covid-19?
A: The U.S. Food and Drug Administration (FDA) has granted emergency use authorization (EUA) for the investigational antiviral remdesivir to treat COVID-19. The EUA will facilitate broader use of remdesivir to treat hospitalized pa
- [P4] gold None, tier None: Q: Have any drugs been approved by the US FDA for the treatment of Covid-19?
A: There are no medicines approved by the FDA as safe and
effective to treat people in the hospital who have COVID-19.

**Cited:** []  **Error:** None

```
SC1 "Remdesivir was approved by the FDA as a treatment for coronavirus." -> NEE (0.64; S=0.16 R=0.36): P1 supports (tier 4); P2 not_applicable (tier 1); P3 refutes (tier 3); P4 not_applicable (tier 1)
```

## av-0669  gold=Conflicting  pred=NEE (1.00)  edge=-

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
SC1 "The Influenza vaccine contains potassium chloride." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 1) [metric: The passage does not discuss any vaccines or their ingredients, only potassium chloride itself.]; P2 irrelevant (tier 3) [metric: The passage discusses potassium chloride as a mineral used in humans, not as an ingredient in vaccines.]; P3 irrelevant (tier 3) [entity: The passage discusses the MMR vaccine, not the Influenza vaccine.]; P4 irrelevant (tier 1) [entity: The passage does not discuss the Influenza vaccine, but rather the Zoster vaccine.]; P5 irrelevant (tier 1) [entity: The passage discusses the Zoster vaccine, not the Influenza vaccine.]
SC2 "The MMRV vaccine contains potassium chloride." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 1) [metric: The passage does not discuss any vaccines or their ingredients, only potassium chloride itself.]; P2 irrelevant (tier 3) [metric: The passage discusses potassium chloride as a mineral used in humans, not as an ingredient in vaccines.]; P3 irrelevant (tier 3) [entity: The passage discusses the MMR vaccine, not the MMRV vaccine.]; P4 irrelevant (tier 1) [entity: The passage does not discuss the MMRV vaccine, but rather the Zoster vaccine.]; P5 irrelevant (tier 1) [entity: The passage discusses the Zoster vaccine, not the MMRV vaccine.]
SC3 "The Varicella vaccine contains potassium chloride." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 1) [metric: The passage does not discuss any vaccines or their ingredients, only potassium chloride itself.]; P2 irrelevant (tier 3) [metric: The passage discusses potassium chloride as a mineral used in humans, not as an ingredient in vaccines.]; P3 irrelevant (tier 3) [entity: The passage discusses the MMR vaccine, not the Varicella vaccine.]; P4 irrelevant (tier 1) [entity: The passage does not discuss the Varicella vaccine, but rather the Zoster vaccine.]; P5 irrelevant (tier 1) [entity: The passage discusses the Zoster vaccine, not the Varicella vaccine.]
SC4 "The Rotavirus vaccine contains potassium chloride." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 1) [metric: The passage does not discuss any vaccines or their ingredients, only potassium chloride itself.]; P2 irrelevant (tier 3) [metric: The passage discusses potassium chloride as a mineral used in humans, not as an ingredient in vaccines.]; P3 irrelevant (tier 3) [entity: The passage discusses the MMR vaccine, not the Rotavirus vaccine.]; P4 irrelevant (tier 1) [entity: The passage does not discuss the Rotavirus vaccine, but rather the Zoster vaccine.]; P5 irrelevant (tier 1) [entity: The passage discusses the Zoster vaccine, not the Rotavirus vaccine.]
SC5 "The Zoster vaccine contains potassium chloride." -> Supported (0.90; S=0.90 R=0.00): P1 irrelevant (tier 1) [metric: The passage does not discuss any vaccines or their ingredients, only potassium chloride itself.]; P2 irrelevant (tier 3) [metric: The passage discusses potassium chloride as a mineral used in humans, not as an ingredient in vaccines.]; P3 irrelevant (tier 3) [entity: The passage discusses the MMR vaccine, not the Zoster vaccine.]; P4 supports (tier 1); P5 supports (tier 1)
```

## av-2552  gold=Conflicting  pred=Refuted (0.90)  edge=-

**Claim:** The antibiotics gentamicin sulfate and polymyxin b are in vaccines and can cause allergic reactions ranging from mild to life-threatening.

- [P1] gold None, tier None: Q: When would a reaction occur for these substances?
A: When someone is severely allergic
- [P2] gold None, tier None: Q: Is gentamicin Sulphate found in vaccines?
A: It is an antibiotic and used in the production of vaccines to stop bacteria growing in them.

Because of this, only trace amounts of these can end up in vaccines
- [P3] gold None, tier None: Q: Is polymyxin B found in vaccines?
A: It is an antibiotic and used in the production of vaccines to stop bacteria growing in them.

Because of this, only trace amounts of these can end up in vaccines

**Cited:** ['P1', 'P2', 'P3']  **Error:** None

```
SC1 "Gentamicin sulfate is in vaccines and can cause allergic reactions ranging from mild to life-threatening." -> Refuted (0.87; S=0.00 R=0.87): P1 refutes (tier 2); P2 refutes (tier 2); P3 irrelevant (tier 2) [entity: The passage does not discuss gentamicin sulfate, but rather polymyxin B.]
SC2 "Polymyxin B is in vaccines and can cause allergic reactions ranging from mild to life-threatening." -> Refuted (0.90; S=0.00 R=0.90): P1 refutes (tier 2); P2 not_applicable (tier 2) [entity: The passage does not discuss polymyxin B.]; P3 refutes (tier 2)
```

## av-1792  gold=Conflicting  pred=Refuted (0.95)  edge=-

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
SC1 "Contraceptive pills can cause cancer." -> Refuted (0.95; S=0.00 R=0.95): P1 refutes (tier 1); P2 not_applicable (tier 3); P3 irrelevant (tier 2) [entity: The passage discusses vitamin B17 deficiency and its potential link to cancer, which is not related to contraceptive pills.]
```

## av-0968  gold=Conflicting  pred=Refuted (0.74)  edge=-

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

**Cited:** ['P4']  **Error:** None

```
SC1 "A Madagascan herbal drink called Covid-Organics is claimed to be a treatment for COVID-19." -> Refuted (0.74; S=0.16 R=0.90): P1 supports (tier 4); P2 not_applicable (tier 1); P3 irrelevant (tier 1) [entity: The passage discusses testing of Artemisia, not the Madagascan herbal drink called Covid-Organics.]; P4 refutes (tier 1)
SC2 "A Madagascan herbal drink called Covid-Organics is claimed to be a cure for COVID-19." -> Refuted (0.74; S=0.16 R=0.90): P1 supports (tier 4); P2 not_applicable (tier 1); P3 irrelevant (tier 1) [entity: The passage discusses testing of Artemisia, not the Madagascan herbal drink called Covid-Organics.]; P4 refutes (tier 1)
```

## av-1233  gold=Conflicting  pred=NEE (1.00)  edge=-

**Claim:** World Health Organization says a “child’s presence in school counts as ‘informed consent’ for vaccination".

- [P1] gold None, tier None: Q: What is the WHOs policy on vaccination for children under the age of 16
A: A 2014 WHO report outlines three commonly used consent processes for vaccination programs: written, verbal and implied.
- [P2] gold None, tier None: Q: According to the WHO, is a child appearing in school tantamount to giving consent for vaccination
A: Some laws and regulations are
in place that identify school- or social-services
officials as appointed guardians for children
and adolescents not living with their parents,
including adolescents i
- [P3] gold None, tier None: Q: How does informed consent work, would parents be contacted in various ways before the consent is implied?
A: An implied consent process by which
parents are informed of imminent vaccination
through social mobilization and communication,
sometimes including letters directly addressed to
the parent
- [P4] gold None, tier None: Q: So if after these communications a parent has not opted out, does a child being at school imply consent?
A: Subsequently, the physical presence
of the child or adolescent, with or without an
accompanying parent at the vaccination session, is
considered to imply consent.

**Cited:** []  **Error:** None

```
SC1 "World Health Organization states that a child’s presence in school counts as ‘informed consent’ for vaccination." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 1) [time: The passage refers to a 2014 WHO report, not the 2020-02-16 date specified in the sub-claim.]; P2 not_applicable (tier 1) [entity: The passage discusses school- or social-services officials as appointed guardians, not a child’s presence in school.]; P3 not_applicable (tier 1); P4 not_applicable (tier 1) [metric: The passage uses 'implied consent' instead of 'informed consent', which is a different metric.]
```

## av-3183  gold=Conflicting  pred=Refuted (0.72)  edge=-

**Claim:** More people who wear masks become sick with COVID-19 compared to non-mask wearers

- [P1] gold None, tier None: Q: In the study, which prompted the claim that more people who wear masks become infected with the COVID-19 virus than people who don't, how many participants were there?
A: There were 314 participants in the study. 154 had tested positive for COVID-19 (case-patients), while 160 had tested negative 
- [P2] gold None, tier None: Q: How many people in the survey reported to have never used a mask?
A: 11 People reported never wearing a mask.
- [P3] gold None, tier None: Q: How many people in the survey reported to have aways used a mask?
A: 216 People reported always wearing a mask.

**Cited:** ['P1']  **Error:** None

```
SC1 "More people who wear masks become sick with COVID-19 compared to non-mask wearers" -> Refuted (0.72; S=0.00 R=0.72): P1 refutes (tier 2); P2 irrelevant (tier 2) [metric: The passage does not discuss the number of people who became sick with COVID-19, but rather the number of people who never wore a mask.]; P3 irrelevant (tier 2) [metric: The passage does not provide information about the number of people who became sick with COVID-19, only the number of people who always wore a mask.]
```

## av-3049  gold=Conflicting  pred=Supported (0.99)  edge=-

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
SC1 "Dogs can detect the presence of COVID-19 on humans." -> Supported (0.99; S=0.99 R=0.00): P1 supports (tier 1); P2 supports (tier 2); P3 supports (tier 2); P4 not_applicable (tier 1); P5 supports (tier 1)
```

## av-1028  gold=Conflicting  pred=NEE (1.00)  edge=-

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

**Cited:** []  **Error:** None

```
SC1 "Novel coronavirus remains infectious in the air for 8 hours." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 1, numbers hedge_mismatch) [quantity: The passage states the virus can live in the air for up to 3 hours, which is less than the 8 hours claimed.]; P2 not_applicable (tier 1) [quantity: The passage does not provide a specific quantity for the infectious period, whereas the sub-claim states 8 hours.]; P3 not_applicable (tier 1, numbers hedge_mismatch) [quantity: The passage states the virus can last up to 3 hours in the air, which is less than the 8 hours claimed.]; P4 not_applicable (tier 1, numbers hedge_mismatch) [quantity: The passage states the virus remains infectious in the air for up to 3 hours, which is less than the 8 hours claimed.]; P5 not_applicable (tier 1, numbers hedge_mismatch) [entity: The passage discusses the stability of SARS-CoV-2 on surfaces, not in the air.]
```

## av-0754  gold=Conflicting  pred=Refuted (0.90)  edge=-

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

**Cited:** ['P1']  **Error:** None

```
SC1 "This year's flu shots contain mercury." -> Refuted (0.90; S=0.00 R=0.90): P1 refutes (tier 1); P3 irrelevant (tier 3) [entity: The passage does not discuss mercury, but rather other vaccines.]; P5 irrelevant (tier 3) [metric: The passage does not discuss mercury, only formaldehyde.]
SC2 "This year's flu shots contain antifreeze." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 1) [metric: Passage discusses mercury, not antifreeze]; P2 not_applicable (tier 2) [metric: The passage discusses squalene, not antifreeze.]; P3 irrelevant (tier 3) [entity: The passage does not discuss antifreeze, but rather other vaccines.]; P5 irrelevant (tier 3) [metric: The passage does not discuss antifreeze, only formaldehyde.]
SC3 "This year's flu shots contain phenol." -> NEE (0.64; S=0.00 R=0.36): P1 irrelevant (tier 1) [metric: Passage discusses mercury, not phenol]; P3 refutes (tier 3); P5 irrelevant (tier 3) [metric: The passage does not discuss phenol, only formaldehyde.]
SC4 "This year's flu shots contain animal blood." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 1) [metric: Passage discusses mercury, not animal blood]; P3 irrelevant (tier 3) [entity: The passage does not discuss animal blood, but rather other vaccines.]; P5 irrelevant (tier 3) [metric: The passage does not discuss animal blood, only formaldehyde.]
SC5 "This year's flu shots contain animal viruses." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 1) [metric: Passage discusses mercury, not animal viruses]; P3 irrelevant (tier 3) [entity: The passage does not discuss animal viruses, but rather other vaccines.]; P4 not_applicable (tier 3) [metric: The passage discusses the presence of egg protein in some flu vaccines, not animal viruses.]; P5 irrelevant (tier 3) [metric: The passage does not discuss animal viruses, only formaldehyde.]
SC6 "This year's flu shots contain formaldehyde." -> NEE (0.64; S=0.00 R=0.36): P1 irrelevant (tier 1) [metric: Passage discusses mercury, not formaldehyde]; P3 irrelevant (tier 3) [entity: The passage does not discuss formaldehyde, but rather other vaccines.]; P5 refutes (tier 3)
```

## av-0156  gold=Conflicting  pred=NEE (1.00)  edge=-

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

**Cited:** []  **Error:** None

```
SC1 "You can test too much for Covid-19." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 2); P2 not_applicable (tier 2); P3 not_applicable (tier 1); P4 irrelevant (tier 2); P5 not_applicable (tier 2)
```

## av-1135  gold=Conflicting  pred=Refuted (0.64)  edge=-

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

**Cited:** ['P1']  **Error:** None

```
SC1 "The coronavirus is spreading so fast that it will infect 70% of humanity in 2020." -> Refuted (0.64; S=0.00 R=0.64): P1 refutes (tier 2) [quantity: The passage states a range of 40-70%, while the sub-claim specifies 70%.]; P2 not_applicable (tier 2) [quantity: The passage states 60% while the sub-claim states 70%.]; P3 not_applicable (tier 2) [quantity: The passage states 60% of the world's population, while the sub-claim states 70% of humanity.]; P4 irrelevant (tier 3); P5 irrelevant (tier 1)
```

## av-0774  gold=NEE  pred=Supported (0.90)  edge=-

**Claim:** Face masks cause inadvertent harm?

- [P1] gold None, tier None: Q: In what setting does the claim say face masks cause inadvertent harm?
A: Breathing over and over exhaled air turns into carbon dioxide, which is why we feel dizzy.
- [P2] gold None, tier None: Q: Is there any data on face masks causing Discomfort and dizziness from breathing resistance of a face mask?
A: Yes A study did look at the various effects of wearing a mask and the corresponding stress on different physiological activities such as breathing,
- [P3] gold None, tier None: Q: What did the study find from face masks and breathing difficulty?
A: the conclusion was that in general increased physical activity leads to more oxygen demand at our tissue level; hence, there could be a less efficient exchange of airflow. But the severity of this also differed from the wearing 
- [P4] gold None, tier None: Q: Are there any other studies?
A: Yes another fascinating study among surgeons who routinely wear the ‘surgical mask’ for operations, there was an increase in heart rates and a decrease in oxygen saturation of their blood, after one hour of putting on this type of mask. But the researchers reported

**Cited:** ['P2']  **Error:** None

```
SC1 "Face masks cause inadvertent harm?" -> Supported (0.90; S=0.90 R=0.00): P1 irrelevant (tier 4) [metric: The passage discusses the buildup of carbon dioxide due to breathing exhaled air, which is not directly related to the claim of face masks causing inadvertent harm.]; P2 supports (tier 1); P3 irrelevant (tier 1) [metric: The passage discusses the efficiency of airflow during physical activity and face masks, but does not directly address inadvertent harm caused by face masks.]; P4 irrelevant (tier 1) [entity: The passage discusses the effect of surgical masks on heart rate and oxygen saturation in surgeons, which is not directly related to the general population's inadvertent harm from face masks.]
```

## av-3048  gold=NEE  pred=Refuted (1.00)  edge=-

**Claim:** Despite pledging to meet net zero emissions by 2050, on current track the UK government will only meet their target by 2099.

- [P1] gold None, tier None: Q: What does 'net zero' mean?
A: Net zero means huge declines in the use of coal, oil and gas.

This requires steps such as halting sales of new internal combustion engine passenger cars, and phasing out all unabated coal and oil power plants.
- [P2] gold None, tier None: Q: Has the UK government pledged to become net zero?
A: Yes The UK prime minister laid out this plan to go net zero,...
historic transitions to remove carbon from 
power, retire the internal combustion engine
from vehicles and start to phase out gas
boilers in homes. But it also that it will be done
- [P3] gold None, tier None: Q: When does the UK plan to be net zero by?
A: The UK government has a binding target to reach net zero
emissions by 2050.
- [P4] gold None, tier None: Q: Has the UK made much progress on  becoming net zero?
A: Emission reduction has slowed to a crawl in recent years, with the amount of carbon released falling only 1.5 per cent in 2018 – less than half the fall of 3.2 per cent in 2017.
- [P5] gold None, tier None: Q: Is the Uk likely to achieve its 2050 target?
A: just one of 25 vital emissions-cutting policies has been delivered.

**Cited:** ['P3']  **Error:** None

```
SC1 "The UK government pledged to meet net zero emissions by 2050." -> Supported (1.00; S=1.00 R=0.00): P1 irrelevant (tier 1); P2 supports (tier 1); P3 supports (tier 1); P4 irrelevant (tier 3); P5 irrelevant (tier 3)
SC2 "On current track, the UK government will meet their net zero emissions target by 2099." -> Refuted (1.00; S=0.00 R=1.00): P1 irrelevant (tier 1); P2 not_applicable (tier 1) [quantity: The passage does not provide a specific year for when the UK government will meet the net zero emissions target, only that it will be done 'fairly by making carbon free alternatives cheaper'.]; P3 refutes (tier 1); P4 irrelevant (tier 3); P5 irrelevant (tier 3)
```

## av-2885  gold=NEE  pred=Supported (0.64)  edge=-

**Claim:** A Biology Experiment By 9th Grade Students Reveals A Dark Truth About Wi-Fi & Gains The Attention Of Scientists

- [P1] gold None, tier None: Q: What happened in the experiment?
A: Some students in Denmark did a school experiment and found cress growing near wi-fi routers went brown.
Apparently the researchers (some 15-year-old schoolchildren, in a classroom experiment in Denmark), decided to run the experiment after noticing they had tro
- [P2] gold None, tier None: Q: What did experts think of the experiment?
A: The suggestion by scientists interviewed about the research is that routers give out heat, and this probably dried out the cress in the rooms with the routers in, so equivalent water was not enough for them.

There have been suggestions that the light 
- [P3] gold None, tier None: Q: Did a biology experiment by ninth grade students reveal a "dark truth" about the dangers of Wi-Fi?
A: No, that is not clear: The study was conducted as a classroom experiment without the proper scientific controls of a professional lab experiment. The girls take 400 seeds and separated them out a

**Cited:** ['P1']  **Error:** None

```
SC1 "A Biology Experiment By 9th Grade Students Reveals A Dark Truth About Wi-Fi & Gains The Attention Of Scientists" -> Supported (0.64; S=0.64 R=0.00): P1 supports (tier 2); P2 irrelevant (tier 2) [entity: The passage discusses the experiment's findings and the experts' thoughts, but does not directly address what experts thought of the experiment itself.]; P3 not_applicable (tier 2)
```

## av-0112  gold=NEE  pred=Refuted (0.90)  edge=-

**Claim:** COVID-19 medical face masks are designed to be worn differently depending on the health of the wearer, masks should be worn colored side out if you are sick and do not want to spread germs around and the white side of the mask is the filter part to be worn facing out when the wearer is not sick, to prevent germs from getting in.

- [P1] gold None, tier None: Q: Has any guidance been issued regarding the correct usage of masks?
A: The World Health Organisation (WHO) produced an infographic which includes the instruction to 'ensure the colored-side faces outwards.'
- [P2] gold None, tier None: Q: how is the face mask properly put on
A: it was worn properly, the face mask is not touched when it is worn.
- [P3] gold irrelevant, tier None: Q: How do masks help with the spread of Covid-19?
A: A well-fitting mask keeps the virus from reaching others. It can also protect the wearer from becoming infected. Also, masks stop people from touching their mouths and faces.

**Cited:** ['P1']  **Error:** None

```
SC1 "COVID-19 medical face masks are designed to be worn differently depending on the health of the wearer, masks should be worn colored side out if you are sick and do not want to spread germs around and the white side of the mask is the filter part to be worn facing out when the wearer is not sick, to prevent germs from getting in." -> Refuted (0.90; S=0.00 R=0.90): P1 refutes (tier 1); P2 irrelevant (tier 4) [entity: The passage does not discuss the design or wearing of medical face masks based on the health of the wearer, but rather how to properly wear the mask without touching it.]; P3 irrelevant (tier 3) [entity: The passage does not discuss the specific design of masks for different health conditions of the wearer, but rather the general function of masks in preventing the spread of the virus.]
```

## av-1533  gold=NEE  pred=Refuted (0.90)  edge=-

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
SC1 "Burn pits - open air waste incineration sites — are behind the purported increase in brain cancer in veterans." -> Refuted (0.90; S=0.00 R=0.90): P1 refutes (tier 1); P2 not_applicable (tier 1) [entity: The passage discusses Vietnam veterans, while the sub-claim is about Iraq war veterans.]; P3 not_applicable (tier 1) [entity: The passage discusses Vietnam veterans, not a general group of veterans or a comparison with Iraq war veterans.]; P4 irrelevant (tier 4) [metric: The passage does not discuss a correlation or lack thereof between burn pits and brain cancer, but rather states that it is unable to say whether long-term health effects are likely to result from exposure.]; P5 irrelevant (tier 4) [entity: The passage does not discuss the claim about burn pits and brain cancer in veterans, but rather asks about the war the veterans are returning from.]
```

## av-1699  gold=NEE  pred=Refuted (0.90)  edge=-

**Claim:** Alkaline foods keep you from getting cancer.

- [P1] gold None, tier None: Q: Does an Alkaline Diet help prevent cancer?
A: There is no evidence to prove  this.
- [P2] gold None, tier None: Q: Has any research been done about alkaline water and cancer?
A: Yes - conclusion - Promotion of alkaline diet and alkaline water to the public for cancer prevention or treatment is not justified.

Despite the promotion of the alkaline diet and alkaline water by the media and salespeople, there is 
- [P3] gold irrelevant, tier None: Q: What is cancer
A: Cancer is when abnormal cells divide in an uncontrolled way

**Cited:** ['P2']  **Error:** None

```
SC1 "Alkaline foods keep you from getting cancer." -> Refuted (0.90; S=0.00 R=0.90): P1 not_applicable (tier 2); P2 refutes (tier 1); P3 irrelevant (tier 1)
```
