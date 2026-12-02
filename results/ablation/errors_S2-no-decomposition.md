# Errors: S2-no-decomposition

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
SC1 "There have been no deaths from the novel coronavirus in South Africa (as of March 12, 2020)" -> NEE (0.83; S=0.17 R=0.00): P1 not_applicable (tier 4) [entity: The passage reports no deaths in 'the province', not in South Africa as a whole, and does not name the province or the country.]; P2 not_applicable (tier 4) [metric: Passage reports case counts, not deaths; it says nothing about whether any deaths occurred.]; P3 supports (tier 4)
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
SC1 "A doctor's office in New South Wales was visited by people who had been exposed to the coronavirus." -> NEE (0.52; S=0.48 R=0.00): P1 not_applicable (tier 2) [other: The passage reports confirmed cases in NSW but says nothing about exposed people visiting a doctor's office.]; P2 supports (tier 2); P3 not_applicable (tier 1) [other: The passage reports confirmed cases in NSW but says nothing about anyone exposed to the virus visiting a doctor's office.]
```

## av-0231  gold=Supported  pred=NEE (0.70)  edge=-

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
SC1 "US healthcare workers still don't have enough PPE during the COVID-19 pandemic" -> NEE (0.70; S=0.30 R=0.00): P1 irrelevant (tier 4) [metric: The passage only defines PPE. It says nothing about whether US healthcare workers have enough of it during COVID-19.]; P2 irrelevant (tier 3) [metric: The passage covers FDA regulation of PPE, not PPE supply shortages among US healthcare workers.]; P3 not_applicable (tier 3) [metric: Passage describes who must wear PPE, not whether there is a shortage of PPE supply.]; P4 not_applicable (tier 3) [metric: Passage only defines what PPE consists of; says nothing about PPE supply or shortages for US healthcare workers.]; P5 supports (tier 3)
```

## av-2860  gold=Supported  pred=Conflicting (0.50)  edge=-

**Claim:** Around 8 crore of India's children have been given the Measles Rubella (MR) vaccination, which was launched in India in February 2017.

- [P1] gold None, tier None: Q: When was the Measles Rubella (MR) vaccination, launched in India?
A: from August 2017 with the aim to eliminate measles and control rubella/congenital rubella syndrome (CRS) by 2020.
- [P2] gold None, tier None: Q: When was the claim about administered vaccine doses made?
A: 01/05/2018
- [P3] gold None, tier None: Q: How many doses of the vaccine in the claim had been given by 2018?
A: The Measles-Rubella campaign started from February 2017 and has been rolled out in 21 states/UTs by July, 2018, covering nearly 9.2 crore children
- [P4] gold None, tier None: Q: How many doses of the Measles-Rubella vaccine # had been given by 2018?
A: nearly 9.2 crore (More than mentioned in the claim but the claim does say "Around"

**Cited:** ['P1', 'P4']  **Error:** None

```
SC1 "Around 8 crore of India's children have been given the Measles Rubella (MR) vaccination, which was launched in India in February 2017." -> Conflicting (0.50; S=0.55 R=0.50): P1 refutes (tier 1); P2 irrelevant (tier 4) [other: The passage gives only the date the claim was made. It says nothing about MR vaccination numbers or the launch date.]; P3 not_applicable (tier 1) [time: The passage gives cumulative coverage as of July 2018, not as of the claim date (May 2018). It does confirm the February 2017 launch.]; P4 supports (tier 1)
```

## av-3414  gold=Supported  pred=NEE (1.00)  edge=-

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
SC1 "US state of Georgia has “almost 100,000 more COVID-19 cases, almost twice as many deaths and almost 600 more nursing home deaths than North Carolina, US." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 2) [other: The passage only gives the date of the debate where the claim was made. It reports no case, death or nursing home figures for Georgia or North Carolina.]; P2 not_applicable (tier 1) [comparator: The passage gives only Georgia's death total, a month after the claim date. It offers no comparison with North Carolina and no case or nursing home figures.]; P3 not_applicable (tier 1) [entity: The passage reports only North Carolina's death total, with no Georgia figures to compare against, and is dated a month after the claim, so it cannot test the Georgia-vs-NC comparison.]; P4 not_applicable (tier 1) [entity: The passage gives only North Carolina's case count, as of a later date (Oct 14 rather than Sep 14). It has no Georgia figures and no deaths or nursing home data, so the comparison cannot be evaluated.]; P5 not_applicable (tier 1) [comparator: The passage gives only Georgia's case count, with no comparison to North Carolina and no figures for deaths or nursing home deaths. It is also dated a month after the claim.]
```

## av-0833  gold=Supported  pred=NEE (1.00)  edge=-

**Claim:** No Covid-19 patients in the United States have been denied a ventilator.

- [P1] gold None, tier None: Q: Was there a ventilator shortage in the USA for covid-19 patients?
A: On April 6, Cuomo said his state had not "lost anyone because we didn't have a bed or we didn't have a ventilator.".
- [P2] gold None, tier None: Q: How many ventilators were available vs people admitted with Covid-19?
A: Around 50% of total ventilators ended up being in use.
- [P3] gold irrelevant, tier None: Q: How many deaths has there been from Covid-19 in United States?
A: 572,200

**Cited:** []  **Error:** None

```
SC1 "No Covid-19 patients in the United States have been denied a ventilator." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 4) [entity: The passage covers only New York state, per Cuomo, not the whole United States, and concerns deaths rather than denial of ventilators.]; P2 not_applicable (tier 1) [entity: The passage covers ventilator utilization in New Jersey only, not whether any US patient was denied a ventilator. A 50% usage rate implies spare capacity there but does not address denials nationwide.]; P3 irrelevant (tier 4) [metric: Passage reports a death count, not whether patients were denied ventilators.]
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
SC1 "The World Health Organization's director-general, Tedros Adhanom Ghebreyesus, overstated the COVID-19 fatality rate." -> NEE (0.83; S=0.17 R=0.00): P1 supports (tier 4); P2 irrelevant (tier 2) [other: The passage covers the history of pandemics and their death tolls. It does not mention Tedros or any COVID-19 fatality rate he stated.]; P3 irrelevant (tier 1) [entity: The passage covers home remedies such as gargling, not Tedros's statements about the COVID-19 fatality rate.]
```

## av-0070  gold=Supported  pred=NEE (1.00)  edge=-

**Claim:** The USA has only 4% of the worlds population but has 25% of the worlds Covid-19 Cases.

- [P1] gold None, tier None: Q: what percentage of world's population lives in USA?
A: about 4%
- [P2] gold None, tier None: Q: What percentage of world's Covid-19 cases are from USA?
A: about 25%
- [P3] gold irrelevant, tier None: Q: Have there been confirmed cases of COVID-19 in children?
A: Yes There has been confirmed cases of COVID-19 in children.

**Cited:** []  **Error:** None

```
SC1 "The USA has only 4% of the worlds population but has 25% of the worlds Covid-19 Cases." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 2) [metric: The passage confirms only the population share (about 4%). It says nothing about the US share of world Covid-19 cases (25%), which is the core of the claim.]; P2 not_applicable (tier 2) [time: The passage comes from a March 2021 archive snapshot, while the claim dates to August 2020. It also does not address the 4% population figure.]; P3 irrelevant (tier 1) [entity: The passage only says children have had confirmed COVID-19 cases. It says nothing about the USA's share of world population or of world cases.]
```

## av-1451  gold=Supported  pred=NEE (1.00)  edge=-

**Claim:** Over the past two years, climate and weather disaster damage has cost the U.S. over $400 billion.

- [P1] gold None, tier None: Q: What was the  cost of climate damage to the U.S in 2017?
A: 2017 was the costliest year on record for natural disasters in the United States, with a price tag of at least $306 billion.
- [P2] gold None, tier None: Q: What was the  cost of climate damage to the U.S in 2018?
A: wildfires push 2018 disaster costs to $91 billion
- [P3] gold irrelevant, tier None: Q: Has there been any testing of 5G on humans?
A: Yes There has been research on exposure to radio frequencies over the years.

**Cited:** []  **Error:** None

```
SC1 "Over the past two years, climate and weather disaster damage has cost the U.S. over $400 billion." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 2) [time: The passage reports only the cost for 2017 (at least $306B). The claim, dated December 2019, covers the past two years (about 2018–2019).]; P2 not_applicable (tier 2) [time: The passage gives costs for 2018 only, not a two-year total, so it cannot confirm or refute the over-$400 billion two-year figure.]; P3 irrelevant (tier 1) [other: The passage covers 5G and radio-frequency exposure testing on humans, not U.S. climate or weather disaster costs.]
```

## av-3248  gold=Refuted  pred=NEE (0.89)  edge=-

**Claim:** Dr. Ebeneezer, a medical doctor and a herbal practitioner at the Amuzu Hospital has instructed men to have sex at least 21 times a month to avoid prostate cancer.

- [P1] gold None, tier None: Q: Who is Dr Ebeneezer?
A: The original article claims Ebeneezer is a medical doctor and a herbal practitioner at the Amuzu Hospital
- [P2] gold None, tier None: Q: Is amount of sex or ejaculation linked to prostate cancer?
A: Yes Evidence suggests that ejaculation frequency may be inversely related to the risk of prostate cancer (PCa), a disease for which few modifiable risk factors have been identified.
- [P3] gold None, tier None: Q: Did the study conclude or recommend that men have sex/ejaculate 21 times per month?
A: No That was not their conclusion, only that more frequent ejaculation is associated with lower risk of prostate cancer.

**Cited:** []  **Error:** None

```
SC1 "Dr. Ebeneezer, a medical doctor and a herbal practitioner at the Amuzu Hospital has instructed men to have sex at least 21 times a month to avoid prostate cancer." -> NEE (0.89; S=0.11 R=0.00): P1 supports (tier 4); P2 not_applicable (tier 1) [entity: The passage reports a study finding that ejaculation frequency may be inversely related to prostate cancer risk. It does not mention Dr. Ebeneezer, Amuzu Hospital, or whether he gave any such instruction, which is the actual subject of the claim.]; P3 not_applicable (tier 1) [entity: The passage concerns a scientific study's conclusions, not whether Dr. Ebeneezer of Amuzu Hospital gave such an instruction.]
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
SC1 "In 2018, US drug prices  declined for the first time in 46 years." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 1) [time: The passage reports a single-month rise (February 2018), not the full-year 2018 change or a 46-year comparison.]; P2 not_applicable (tier 1) [time: The passage reports a single monthly change for February 2018, not the full-year 2018 change, so it gives no historical comparison over 46 years.]; P3 not_applicable (tier 1) [time: The passage reports a February 2017 monthly CPI change, not the 2018 annual change or the 46-year comparison.]; P4 not_applicable (tier 1) [time: The passage reports a February 2017 monthly change. The sub-claim concerns the 2018 annual decline and the 46-year comparison.]; P5 not_applicable (tier 2) [metric: The passage counts brand-name price hikes versus cuts over seven months, not an overall annual drug price index decline.]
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
SC1 "Drinking water regularly will kill COVID-19." -> NEE (0.83; S=0.00 R=0.17): P1 refutes (tier 4); P2 irrelevant (tier 1) [metric: The passage describes how the virus enters the body (eyes, nose, mouth). It says nothing about whether drinking water kills the virus.]; P3 not_applicable (tier 1) [other: The passage covers infection routes (eyes, nose, mouth) and says nothing about whether drinking water kills the virus. At most it indirectly undercuts a mouth-only premise.]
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
SC1 "A charitable hospital in Pakistan charged patients for novel coronavirus tests" -> NEE (0.84; S=0.00 R=0.16): P1 not_applicable (tier 4); P2 refutes (tier 4); P3 irrelevant (tier 1) [entity: Passage concerns a patent filing for COVID tests, not a Pakistani charitable hospital charging patients.]
```

## av-0932  gold=Refuted  pred=NEE (0.36)  edge=-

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
SC1 "Consuming ewedu will cure COVID-19." -> NEE (0.36; S=0.44 R=0.64): P1 irrelevant (tier 2) [metric: The passage only describes what ewedu is as a West African vegetable. It says nothing about COVID-19 or about any cure.]; P2 supports (tier 2); P3 refutes (tier 2)
```

## av-0196  gold=Refuted  pred=NEE (1.00)  edge=-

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
SC1 "COVID-19 cases in the Baranguay UP campus increased due to the SONAgkaisa rally held there on July 27 2020." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 2) [other: Passage only confirms the rally date; it says nothing about COVID-19 cases on the UP campus or any causal link.]; P2 not_applicable (tier 4); P3 irrelevant (tier 1) [metric: The passage gives only the general COVID-19 incubation period. It says nothing about case counts at the UP campus or about the July 27 rally.]; P4 irrelevant (tier 2) [other: The passage covers the general COVID-19 incubation period. It says nothing about cases on the UP campus or the July 27 rally. The incubation figures hint that a rise in cases by July 31 would be hard to attribute to the rally, but the passage never makes that point.]; P5 not_applicable (tier 2) [metric: Passage only confirms the rally date; it says nothing about COVID-19 cases on the UP campus or any causal link.]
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
SC1 "Data from a Philippine General Hospital claims that there is a correlation between grocery shopping and COVID-19" -> NEE (0.66; S=0.00 R=0.34): P1 not_applicable (tier 1) [entity: The passage gives the CDC's general guidance on how the virus spreads. It does not mention any Philippine General Hospital data on grocery shopping, so it cannot confirm or refute that such data exists.]; P2 refutes (tier 4); P3 refutes (tier 4)
```

## av-0471  gold=Refuted  pred=Supported (0.56)  edge=-

**Claim:** Vijaya Hospital founder's son died of Covid-19

- [P1] gold None, tier None: Q: Who runs the Vijaya hospital?
A: Vijaya Hospital Group runs Vijaya Hospital and Vijaya Health Centre at Vadapalani in Chennai. The group is founded by B. Nagi Reddy, publisher of children’s magazine ‘Chandamama’, founder of Vijaya Vauhini Studios. One of Nagi Reddy’s sons, Viswanatha Reddy is the
- [P2] gold None, tier None: Q: Who is the person who died?
A: Sarath Reddy, son of B. Viswanatha Reddy and grandson of B. Nagi Reddy
- [P3] gold None, tier None: Q: How did he die?
A: B. Sarath Reddy died of Coronavirus on June 19. Jeeva said that Sarath Reddy was infected by the virus a few days ago and put on a ventilator at Vijaya Health Centre before he breathed his last.
- [P4] gold None, tier None: Q: Does B. Viswanatha Reddy work at B. Nagi Reddy Hospital?
A: Yes B. Viswanatha Reddy is the Chief Administrative Officer.

**Cited:** ['P3']  **Error:** None

```
SC1 "Vijaya Hospital founder's son died of Covid-19" -> Supported (0.56; S=0.56 R=0.00): P1 not_applicable (tier 3) [other: The passage describes the founder and his son's administrative role but says nothing about any death or Covid-19.]; P2 not_applicable (tier 2) [entity: The passage reports the death of B. Nagi Reddy's grandson, not a founder's son. It also never mentions Vijaya Hospital, so it cannot link the death to that hospital's founder.]; P3 supports (tier 2); P4 irrelevant (tier 3) [other: The passage only states that B. Viswanatha Reddy is Chief Administrative Officer. It says nothing about the founder's son dying or about Covid-19.]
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
SC1 "Nigeria’s cancer cases are about 15% of all cases in West Africa." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 1) [metric: The passage gives only Nigeria's absolute case count (GLOBOCAN 2020). It gives no West Africa total and no share, so the 15% figure cannot be checked.]; P2 not_applicable (tier 1) [entity: The passage gives only the West Africa total and no figure for Nigeria, so Nigeria's share cannot be determined from it.]; P3 irrelevant (tier 4) [entity: The passage is an arithmetic check on two unlabeled numbers. It never mentions Nigeria, West Africa or cancer cases, so nothing ties those figures to the claim.]
```

## av-0669  gold=Conflicting  pred=Supported (0.72)  edge=-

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

**Cited:** ['P4', 'P5']  **Error:** None

```
SC1 "The Influenza, MMRV, Varicella, Rotavirus and Zoster vaccines  contain potassium chloride," -> Supported (0.72; S=0.72 R=0.00): P1 irrelevant (tier 1) [other: The passage only defines potassium chloride as a chemical. It does not mention any vaccines or their ingredients.]; P2 irrelevant (tier 2) [entity: The passage covers potassium chloride as a treatment for hypokalemia and says nothing about vaccine ingredients.]; P3 not_applicable (tier 4) [entity: Passage concerns the MMR vaccine, not the MMRV, influenza, varicella, rotavirus or zoster vaccines named in the claim.]; P4 supports (tier 1); P5 supports (tier 1)
```

## av-2552  gold=Conflicting  pred=NEE (1.00)  edge=-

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
SC1 "The antibiotics gentamicin sulfate and polymyxin b are in vaccines and can cause allergic reactions ranging from mild to life-threatening." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 2); P2 not_applicable (tier 2); P3 not_applicable (tier 2)
```

## av-0679  gold=Conflicting  pred=NEE (0.32)  edge=-

**Claim:** In May 2020 cases, numbers and deaths of COVID-19 were in decline, all over America.

- [P1] gold None, tier None: Q: Were Covid-10 cases & deaths in the US declining in May 2020?
A: Cases, generally were declining
- [P2] gold None, tier None: Q: Were Covid-10 cases & deaths in the US declining in May 2020?
A: Deaths generally were declining.
- [P3] gold None, tier None: Q: Is the general decline in Covid-19 cases and deaths evident in all US states?
A: No Some states are seeing new cases rise and some have 'hot spots'.

**Cited:** []  **Error:** None

```
SC1 "In May 2020 cases, numbers and deaths of COVID-19 were in decline, all over America." -> NEE (0.32; S=0.44 R=0.68): P1 supports (tier 2); P2 not_applicable (tier 2); P3 refutes (tier 2)
```

## av-1792  gold=Conflicting  pred=NEE (0.66)  edge=-

**Claim:** contraceptive pills can cause cancer.

- [P1] gold None, tier None: Q: Do contraceptive pills causes cancer ?
A: The Pill and cancer

While high dose Pills reduce your risk of cancer of the ovary and womb if used in the long term, it is not clear whether lower dose Pills like Femodene ED also provide the same protective effects. However, it also seems that taking th
- [P2] gold None, tier None: Q: What is the name of birth control pills that causes cancer ?
A: The combined oral contraceptive pill (COCP), often referred to as the birth control pill or colloquially as "the pill", is a type of birth control that is designed to be taken orally by women. It includes a combination of an estrogen
- [P3] gold irrelevant, tier None: Q: What can a Vitamin B17 deficiency cause on the body?
A: A common theory suggests that cancer is caused by a deficiency in vitamin B17

**Cited:** []  **Error:** None

```
SC1 "contraceptive pills can cause cancer." -> NEE (0.66; S=0.34 R=0.00): P1 supports (tier 3); P2 not_applicable (tier 2) [metric: The passage describes what COCPs are, their usage statistics, and their WHO essential medicine status; it says nothing about cancer risk. The Q framing presupposes cancer, but the answer text does not address it.]; P3 irrelevant (tier 2) [entity: The passage discusses vitamin B17 deficiency as a cause of cancer, not contraceptive pills.]
```

## av-0497  gold=Conflicting  pred=Refuted (0.60)  edge=-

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

**Cited:** ['P4']  **Error:** None

```
SC1 "Pregnant women are not more susceptible to COVID-19." -> Refuted (0.60; S=0.00 R=0.60): P1 not_applicable (tier 1); P2 not_applicable (tier 1); P3 not_applicable (tier 1) [entity: The passage describes increased risk of severe COVID-19 only for a subgroup of pregnant women (older, overweight, with comorbidities). It addresses severity rather than general susceptibility of all pregnant women. Its broader remark is about respiratory infections in general.]; P4 refutes (tier 1); P5 not_applicable (tier 4) [metric: The passage addresses the severity of illness (ICU care, ventilation) in pregnant women with COVID-19, not susceptibility to infection. It also says the overall risk is low.]
```

## av-0968  gold=Conflicting  pred=NEE (1.00)  edge=-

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

**Cited:** []  **Error:** None

```
SC1 "A Madagascan herbal drink called Covid-Organics, is a treatment or a cure, for COVID-19." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 2) [metric: The passage describes the drink's ingredients, not whether it treats or cures COVID-19.]; P2 not_applicable (tier 1) [entity: Passage discusses Artemisia annua in general, not the specific Covid-Organics drink, and says it is only being considered and should be tested.]; P3 not_applicable (tier 1) [entity: The passage discusses planned lab testing of Artemisia annua extract, not the Covid-Organics drink specifically. It offers no efficacy evidence either way.]; P4 not_applicable (tier 1) [entity: The passage studies Artemisia herba-alba phytochemicals in silico, not the Covid-Organics drink, which is not mentioned.]
```

## av-3183  gold=Conflicting  pred=NEE (1.00)  edge=-

**Claim:** More people who wear masks become sick with COVID-19 compared to non-mask wearers

- [P1] gold None, tier None: Q: In the study, which prompted the claim that more people who wear masks become infected with the COVID-19 virus than people who don't, how many participants were there?
A: There were 314 participants in the study. 154 had tested positive for COVID-19 (case-patients), while 160 had tested negative 
- [P2] gold None, tier None: Q: How many people in the survey reported to have never used a mask?
A: 11 People reported never wearing a mask.
- [P3] gold None, tier None: Q: How many people in the survey reported to have aways used a mask?
A: 216 People reported always wearing a mask.

**Cited:** []  **Error:** None

```
SC1 "More people who wear masks become sick with COVID-19 compared to non-mask wearers" -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 2) [metric: The passage gives only the study's participant counts. It does not report infection rates among mask wearers versus non-wearers.]; P2 not_applicable (tier 2) [metric: The passage gives only the count of respondents who never wore a mask. It does not compare COVID-19 illness rates between mask wearers and non-wearers.]; P3 not_applicable (tier 2) [metric: The passage gives only a count of respondents who always wore masks. It does not compare COVID-19 illness rates between mask wearers and non-wearers.]
```

## av-3049  gold=Conflicting  pred=Supported (0.91)  edge=-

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

**Cited:** ['P1', 'P3', 'P5']  **Error:** None

```
SC1 "Dogs can smell COVID-19 on humans." -> Supported (0.91; S=0.91 R=0.00): P1 supports (tier 1); P2 not_applicable (tier 2); P3 supports (tier 2); P4 not_applicable (tier 1); P5 supports (tier 1)
```

## av-2881  gold=Conflicting  pred=Supported (0.75)  edge=-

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

**Cited:** ['P4']  **Error:** None

```
SC1 "Garlic can kill brain cancer cells" -> Supported (0.75; S=0.75 R=0.00): P1 not_applicable (tier 4); P2 not_applicable (tier 1) [metric: The passage concerns whether eating garlic lowers general cancer risk and how much is needed. It does not address garlic killing brain cancer cells.]; P3 not_applicable (tier 1); P4 supports (tier 1); P5 not_applicable (tier 1) [condition: The passage covers a lab study of isolated garlic compounds on cells and explicitly says it did not test eating garlic in people. It warns that no conclusions about human health can be drawn.]
```

## av-0754  gold=Conflicting  pred=NEE (0.60)  edge=-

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
SC1 "Ingredients in this years flu shots include mercury, antifreeze, phenol, animal blood, animal viruses and formaldehyde." -> NEE (0.60; S=0.00 R=0.40): P1 not_applicable (tier 1); P2 not_applicable (tier 2) [time: The passage comes from a 2009 article and only says the vaccine lacks squalene. It does not address mercury, antifreeze, phenol, animal blood, animal viruses or formaldehyde, or the 2020 flu shots.]; P3 not_applicable (tier 2) [entity: The passage lists phenol in pneumonia, typhoid, smallpox and polio vaccines, not flu shots, and does not address the other listed ingredients.]; P4 refutes (tier 2); P5 not_applicable (tier 2)
```

## av-0156  gold=Conflicting  pred=NEE (0.42)  edge=-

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
SC1 "You can test too much for Covid-19." -> NEE (0.42; S=0.58 R=0.36): P1 refutes (tier 2); P2 supports (tier 2); P3 not_applicable (tier 1) [other: The passage gives guidance on when to get tested. It does not address whether testing can be excessive or what the national testing level was in 2020.]; P4 not_applicable (tier 2); P5 supports (tier 2)
```

## av-1135  gold=Conflicting  pred=NEE (1.00)  edge=-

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
SC1 "The coronavirus is spreading so fast that it will infect 70% of humanity in 2020." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 2) [time: The passage gives an expert projection of 40-70% infected with no timeframe; the claim asserts 70% within 2020.]; P2 not_applicable (tier 2) [condition: The passage reports an expert's hypothetical projection of 60% infection 'if unchecked', with no time frame. It does not say the virus will infect 70% of humanity in 2020.]; P3 not_applicable (tier 2) [condition: The passage gives a conditional projection that holds only if the virus is not controlled. It gives no timeframe of 2020 and no definitive prediction, whereas the claim asserts that 70% will certainly be infected in 2020.]; P4 irrelevant (tier 2) [metric: The passage describes measures taken to control spread. It gives no projection of the share of humanity that would be infected in 2020.]; P5 irrelevant (tier 1) [metric: The passage gives only the world population estimate and says nothing about coronavirus spread or infection rates.]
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

## av-1077  gold=NEE  pred=Refuted (0.56)  edge=-

**Claim:** Information from Vienna's laboratory studying Covid 19 has found that the vast majority of people who died from Covid had ibuprofen in their system.

- [P1] gold None, tier None: Q: what problems can ibuprofen bring to health?
A: Some medical experts believe ibuprofen’s anti-inflammatory properties could dampen the immune system’s response to fighting off COVID-19.
- [P2] gold None, tier None: Q: is there any scientific link between covid complications and ibuprofen
A: professionals say that there’s no scientific evidence that links ibuprofen and other anti-inflammatory medications with COVID-19 complications.
- [P3] gold irrelevant, tier None: Q: Does WHO recommend had clapping to prevent/kill Covid-19?
A: No Not mentioned on their advice pages

**Cited:** ['P2']  **Error:** None

```
SC1 "Information from Vienna's laboratory studying Covid 19 has found that the vast majority of people who died from Covid had ibuprofen in their system." -> Refuted (0.56; S=0.00 R=0.56): P1 not_applicable (tier 2) [other: The passage only says some experts believe ibuprofen could dampen the immune response. It does not mention a Vienna lab or ibuprofen being found in people who died.]; P2 refutes (tier 2); P3 irrelevant (tier 1) [other: The passage is about whether WHO recommends hand clapping against Covid-19. It says nothing about ibuprofen or a Vienna laboratory.]
```

## av-0368  gold=NEE  pred=Refuted (0.69)  edge=-

**Claim:** PCR (polymerase chain reaction) tests for coronavirus pierce the blood-brain barrier.

- [P1] gold None, tier None: Q: Are pcr tests for covid unsafe?
A: Safely and easily be performed by the patient in their own car or at home.
- [P2] gold None, tier None: Q: How is a PCR test performed?
A: Usually that means a narrow swab is placed in a person's nose or mouth to collect cells from the back of the throat.

"An upper respiratory specimen, particularly a nasopharyngeal swab, is the most common sample collected to reliably detect the virus," says Dr. Rod
- [P3] gold irrelevant, tier None: Q: Are COVID-19 (Polymerase chain reaction (PCR) tests accurate?
A: a nonprofit research center in Geneva, tested five COVID-19 RT-PCR tests and found that all five achieved 100% sensitivity on positive samples, and at least 96% specificity on negative samples in a laboratory setting.

**Cited:** ['P1', 'P2']  **Error:** None

```
SC1 "PCR (polymerase chain reaction) tests for coronavirus pierce the blood-brain barrier." -> Refuted (0.69; S=0.00 R=0.69): P1 refutes (tier 2); P2 refutes (tier 2); P3 irrelevant (tier 2) [metric: The passage covers the diagnostic accuracy of PCR tests. It says nothing about swabs or tests piercing the blood-brain barrier.]
```

## av-0577  gold=NEE  pred=Supported (0.56)  edge=-

**Claim:** Vitamin D helps protect against COVID-19.

- [P1] gold None, tier None: Q: How can Vitamin D help reduce COVID-19?
A: Vitamin D may strengthen the immune system, particularly of people whose Vitamin D levels are low
- [P2] gold None, tier None: Q: How can Vitamin D help reduce COVID-19?
A: Vitamin D supplements might protect against respiratory infections - particularly in patients who were very vitamin D deficient.
- [P3] gold None, tier None: Q: Is there evidence to suggest that vitamin D could prevent or treat COVID-19?
A: We found no clinical evidence on vitamin D in COVID-19. There was no evidence related to vitamin D deficiency predisposing to COVID-19, nor were there studies of supplementation for preventing or treating COVID-19.
- [P4] gold None, tier None: Q: Could vitamin D help decrease the chance of covid 19?
A: “There are many crackpot claims about miracle cures floating around,” he wrote, “but the science supports the possibility – although not the proof – that Vitamin D may strengthen the immune system, particularly of people whose Vitamin D lev

**Cited:** ['P1']  **Error:** None

```
SC1 "Vitamin D helps protect against COVID-19." -> Supported (0.56; S=0.56 R=0.00): P1 supports (tier 2); P2 not_applicable (tier 1) [condition: The passage reports that vitamin D might protect against respiratory infections in general, especially in deficient patients. It gives no COVID-19-specific evidence, and the source predates the pandemic.]; P3 not_applicable (tier 1); P4 not_applicable (tier 2)
```

## av-3210  gold=NEE  pred=Refuted (0.60)  edge=-

**Claim:** The CDC has said over 98,000 people had non-COVID related deaths because of hospitals that were closed down for non-essential services

- [P1] gold None, tier None: Q: Have 98,000 people had non-COVID related deaths because of hospitals that were closed down for non-essential services?
A: A July report in the Journal of the American Medical Association found 87,000 excess deaths nationwide from March 1 to April 25, with 45 percent of those, or more than 30,000,
- [P2] gold None, tier None: Q: Have the CDC reported on this?
A: A CDC report posted Tuesday said an estimated 299,028 excess deaths (above the expected baseline) occurred from late January through Oct. 3 in the United States.

About 198,000, or two-thirds, were attributed to COVID-19, the CDC said. This leaves about 100,000 e
- [P3] gold irrelevant, tier None: Q: What age range has the highest COVID-19 death rate?
A: As of April 14, 72.3 percent of the 6,839 COVID-19 deaths in New York City had occurred among people over the age of 65, according to the New York City Department of Health.

**Cited:** ['P1']  **Error:** None

```
SC1 "The CDC has said over 98,000 people had non-COVID related deaths because of hospitals that were closed down for non-essential services" -> Refuted (0.60; S=0.00 R=0.60): P1 refutes (tier 1); P2 not_applicable (tier 1) [metric: The CDC figure is for excess deaths not attributed to COVID-19. The passage does not say these deaths were caused by hospitals closing for non-essential services, which is the causal attribution the claim makes.]; P3 irrelevant (tier 4) [entity: The passage covers the age distribution of COVID-19 deaths in NYC. It says nothing about non-COVID deaths, hospital closures or any CDC statement.]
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

## av-2853  gold=NEE  pred=Supported (0.60)  edge=-

**Claim:** 100% neem coating resulted in improvement in soil health and a reduction in pest and disease attacks.

- [P1] gold None, tier None: Q: Has there been any information published on what effect Neem Coated Urea has on soil health and pest and disease attacks?
A: The annual report (2017-18) of the Department of Fertilizers mentions that ‘the Neem Coated Urea has received high acceptance among the farmers considering its benefits on 
- [P2] gold None, tier None: Q: What have reports found regarding 100% Neem Coating?
A: A annual (2017-18) report of the Department of Fertilizers found that " The Neem Coated Urea has received high
acceptance among the farmers considering its benefits on soil
fertility/conservation, higher yield pest
control."
- [P3] gold irrelevant, tier None: Q: What is the ICMR?
A: ICMR- National Centre for Disease Informatics and Research

**Cited:** ['P2']  **Error:** None

```
SC1 "100% neem coating resulted in improvement in soil health and a reduction in pest and disease attacks." -> Supported (0.60; S=0.60 R=0.00): P1 not_applicable (tier 3); P2 supports (tier 1); P3 irrelevant (tier 1) [other: The passage only identifies ICMR-NCDIR. It says nothing about neem coating, soil health, or pest and disease attacks.]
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
SC1 "The World Health Organization reports that in 2018, 4% of deaths in Nigeria were caused by cancer." -> Supported (0.70; S=0.70 R=0.00): P1 supports (tier 1); P2 not_applicable (tier 1) [metric: The passage reports combined NCD mortality probability for ages 30-70, not the share of all deaths caused by cancer.]; P3 not_applicable (tier 2) [metric: Passage gives an absolute number of cancer deaths from the Global Cancer Observatory, not the share of all deaths attributed to cancer as reported by WHO.]
```

## av-0112  gold=NEE  pred=Refuted (0.75)  edge=-

**Claim:** COVID-19 medical face masks are designed to be worn differently depending on the health of the wearer, masks should be worn colored side out if you are sick and do not want to spread germs around and the white side of the mask is the filter part to be worn facing out when the wearer is not sick, to prevent germs from getting in.

- [P1] gold None, tier None: Q: Has any guidance been issued regarding the correct usage of masks?
A: The World Health Organisation (WHO) produced an infographic which includes the instruction to 'ensure the colored-side faces outwards.'
- [P2] gold None, tier None: Q: how is the face mask properly put on
A: it was worn properly, the face mask is not touched when it is worn.
- [P3] gold irrelevant, tier None: Q: How do masks help with the spread of Covid-19?
A: A well-fitting mask keeps the virus from reaching others. It can also protect the wearer from becoming infected. Also, masks stop people from touching their mouths and faces.

**Cited:** ['P1']  **Error:** None

```
SC1 "COVID-19 medical face masks are designed to be worn differently depending on the health of the wearer, masks should be worn colored side out if you are sick and do not want to spread germs around and the white side of the mask is the filter part to be worn facing out when the wearer is not sick, to prevent germs from getting in." -> Refuted (0.75; S=0.00 R=0.75): P1 refutes (tier 1); P2 not_applicable (tier 4) [metric: The passage covers general proper wear, such as not touching the mask. It says nothing about which side should face out depending on the wearer's health.]; P3 not_applicable (tier 2) [other: The passage covers general mask benefits: protecting others, protecting the wearer and discouraging face touching. It says nothing about which side faces out or whether orientation should change with the wearer's health.]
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

**Cited:** ['P1', 'P2']  **Error:** None

```
SC1 "Alkaline foods keep you from getting cancer." -> Refuted (0.90; S=0.00 R=0.90): P1 refutes (tier 2); P2 refutes (tier 1); P3 irrelevant (tier 2) [other: The passage only defines cancer as abnormal cells dividing uncontrollably. It says nothing about alkaline foods or cancer prevention.]
```
