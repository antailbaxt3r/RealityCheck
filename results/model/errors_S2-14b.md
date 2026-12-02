# Errors: S2-14b

## av-1150  gold=Supported  pred=Refuted (0.64)  edge=-

**Claim:** There have been no deaths from the novel coronavirus in South Africa (as of March 12, 2020)

- [P1] gold None, tier None: Q: were there any death in the province as of march 12th
A: No there was no death and even the news of a family of 3 dying because of the virus was fake
- [P2] gold None, tier None: Q: How many cases of Covid 19 had South Africa reported by March 12 2020?
A: A total of 17 positive covid  cases as of March 12.
- [P3] gold None, tier None: Q: When was South Africa's first confirmed covid death?
A: The first death from the disease was reported on 27 March 2020.

**Cited:** ['P3']  **Error:** None

```
SC1 "There have been no deaths from the novel coronavirus in South Africa (as of March 12, 2020)" -> Refuted (0.64; S=0.16 R=0.80): P1 supports (tier 4); P2 not_applicable (tier 3) [quantity: The passage discusses the number of cases, not deaths.]; P3 refutes (tier 2) [time: The passage indicates that the first death occurred on 27 March 2020, which is after the claim's specified date of 12 March 2020.]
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
SC1 "MMR Vaccine does not cause autism in children." -> Conflicting (0.95; S=1.00 R=0.95): P1 refutes (tier 1); P2 supports (tier 1); P3 irrelevant (tier 1) [metric: The passage discusses deaths caused by the MMR vaccine, not autism.]
```

## av-2860  gold=Supported  pred=NEE (0.49)  edge=-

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
SC1 "Around 8 crore of India's children have been given the Measles Rubella (MR) vaccination." -> NEE (0.49; S=0.51 R=0.00): P1 irrelevant (tier 1); P2 supports (tier 4, numbers match); P3 supports (tier 3, numbers match) [quantity: The passage states 'nearly 9.2 crore' children were vaccinated, which is more specific and different from the claim's 'around 8 crore'.]; P4 supports (tier 3, numbers match) [quantity: The passage states 'nearly 9.2 crore' which is more than the claim's 'around 8 crore'.]
SC2 "The Measles Rubella (MR) vaccination was launched in India in February 2017." -> Supported (1.00; S=1.00 R=0.00): P1 supports (tier 1, numbers match) [quantity: The passage states the launch date as August 2017, which is different from the claim's February 2017.]; P2 supports (tier 4, numbers match); P3 supports (tier 3, numbers match); P4 supports (tier 3, numbers match)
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
SC1 "Georgia has almost 100,000 more COVID-19 cases than North Carolina." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 2); P2 irrelevant (tier 1) [metric: The passage discusses deaths, not cases.]; P3 irrelevant (tier 1) [entity: The passage discusses North Carolina's cases, not Georgia's cases relative to North Carolina.]; P4 irrelevant (tier 1) [entity: The passage provides the number of cases for North Carolina, but does not provide the number of cases for Georgia.]; P5 irrelevant (tier 1) [comparator: The passage only provides the number of cases in Georgia, not in North Carolina.]
SC2 "Georgia has almost twice as many deaths as North Carolina." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 2); P2 not_applicable (tier 1) [comparator: The passage only provides Georgia's total deaths, not North Carolina's.]; P3 not_applicable (tier 1) [entity: The passage discusses North Carolina's deaths, not Georgia's deaths relative to North Carolina.]; P4 irrelevant (tier 1) [entity: The passage provides the number of cases for North Carolina, but does not provide the number of deaths for either state.]; P5 irrelevant (tier 1) [comparator: The passage only provides the number of cases in Georgia, not in North Carolina, and does not mention deaths.]
SC3 "Georgia has almost 600 more nursing home deaths than North Carolina." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 2); P2 irrelevant (tier 1) [metric: The passage does not provide information on nursing home deaths.]; P3 irrelevant (tier 1) [entity: The passage discusses North Carolina's nursing home deaths, not Georgia's nursing home deaths relative to North Carolina.]; P4 irrelevant (tier 1) [entity: The passage provides the number of cases for North Carolina, but does not provide the number of nursing home deaths for either state.]; P5 irrelevant (tier 1) [comparator: The passage only provides the number of cases in Georgia, not in North Carolina, and does not mention nursing home deaths.]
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
SC1 "No Covid-19 patients in the United States have been denied a ventilator." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 4, numbers match) [entity: The passage discusses a statement made by Cuomo about New York state, not a nationwide situation.]; P2 irrelevant (tier 1, numbers match) [metric: The passage discusses the percentage of ventilators in use, not ventilator denials.]; P3 irrelevant (tier 4, numbers match)
```

## av-1057  gold=Supported  pred=NEE (1.00)  edge=-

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
SC1 "The World Health Organization's director-general, Tedros Adhanom Ghebreyesus, overstated the COVID-19 fatality rate." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 3) [quantity: The passage states a specific fatality rate of 'about 3.4%', which is a different quantity than 'overstated'.]; P2 irrelevant (tier 3); P3 irrelevant (tier 1)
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
SC1 "Climate and weather disaster damage has cost the U.S. over $400 billion over the past two years." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 2, numbers contradicts) [time: The passage discusses the cost of climate and weather disaster damage in 2017, while the sub-claim is about the past two years.]; P2 not_applicable (tier 2, numbers contradicts) [time: The passage discusses costs for 2018 only, while the sub-claim is about costs over the past two years.]; P3 irrelevant (tier 1)
```

## av-3248  gold=Refuted  pred=NEE (0.64)  edge=-

**Claim:** Dr. Ebeneezer, a medical doctor and a herbal practitioner at the Amuzu Hospital has instructed men to have sex at least 21 times a month to avoid prostate cancer.

- [P1] gold None, tier None: Q: Who is Dr Ebeneezer?
A: The original article claims Ebeneezer is a medical doctor and a herbal practitioner at the Amuzu Hospital
- [P2] gold None, tier None: Q: Is amount of sex or ejaculation linked to prostate cancer?
A: Yes Evidence suggests that ejaculation frequency may be inversely related to the risk of prostate cancer (PCa), a disease for which few modifiable risk factors have been identified.
- [P3] gold None, tier None: Q: Did the study conclude or recommend that men have sex/ejaculate 21 times per month?
A: No That was not their conclusion, only that more frequent ejaculation is associated with lower risk of prostate cancer.

**Cited:** []  **Error:** None

```
SC1 "Dr. Ebeneezer is a medical doctor at Amuzu Hospital." -> NEE (0.64; S=0.36 R=0.00): P1 supports (tier 3); P2 irrelevant (tier 1) [entity: The passage does not mention Dr. Ebeneezer or Amuzu Hospital.]; P3 irrelevant (tier 1) [entity: The passage does not mention Dr. Ebeneezer or Amuzu Hospital.]
SC2 "Dr. Ebeneezer is a herbal practitioner at Amuzu Hospital." -> NEE (0.64; S=0.36 R=0.00): P1 supports (tier 3); P2 irrelevant (tier 1) [entity: The passage does not mention Dr. Ebeneezer or Amuzu Hospital.]; P3 irrelevant (tier 1) [entity: The passage does not mention Dr. Ebeneezer or Amuzu Hospital.]
SC3 "Dr. Ebeneezer has instructed men to have sex at least 21 times a month." -> NEE (0.64; S=0.36 R=0.00): P1 supports (tier 3, numbers match); P2 irrelevant (tier 1, numbers match) [entity: The passage does not mention Dr. Ebeneezer or Amuzu Hospital.]; P3 not_applicable (tier 1, numbers match) [entity: The passage does not mention Dr. Ebeneezer or Amuzu Hospital.]
SC4 "Dr. Ebeneezer's instruction is to avoid prostate cancer." -> NEE (0.64; S=0.36 R=0.00): P1 supports (tier 3); P2 irrelevant (tier 1) [entity: The passage does not mention Dr. Ebeneezer or Amuzu Hospital.]; P3 not_applicable (tier 1) [entity: The passage does not mention Dr. Ebeneezer or Amuzu Hospital.]
```

## av-0110  gold=Refuted  pred=NEE (0.80)  edge=-

**Claim:** The United States has reached herd immunity for COVID-19

- [P1] gold None, tier None: Q: At the time of claim had the USA reached herd Immunity?
A: "We've not reached herd immunity," Dr John Wherry, the director of the University of Pennsylvania's Institute of Immunology said.
- [P2] gold None, tier None: Q: What percent of the population would need to be  immune to Covid19 in order to establish herd immunity?
A: 70%-90%
- [P3] gold None, tier None: Q: What percent of the US population is immune to covid 19?
A: The number of confirmed infections in the US is about five million, which is less than two percent of the population.

**Cited:** []  **Error:** None

```
SC1 "The United States has reached herd immunity for COVID-19" -> NEE (0.80; S=0.00 R=0.20): P1 refutes (tier 4); P2 not_applicable (tier 2) [quantity: The passage discusses the percentage of the population that needs to be immune to achieve herd immunity, but does not provide a specific percentage for the United States on the given date.]; P3 not_applicable (tier 2) [metric: The passage discusses confirmed infections rather than herd immunity status.]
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
SC1 "Cancer is Candida or Fungus." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 1) [entity: The passage describes cancer as abnormal cell division, not as Candida or Fungus.]; P2 not_applicable (tier 1) [entity: The passage discusses the origins of cancer in general, not specifically Candida or Fungus.]; P3 irrelevant (tier 1) [entity: The passage provides information about the total number of cancer cases in Nigeria in 2020, but does not address the claim that cancer is Candida or Fungus.]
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
SC1 "In 2018, US drug prices declined." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 1) [time: The passage provides data for February 2018, while the sub-claim is about the entire year of 2018.]; P2 not_applicable (tier 1) [time: The passage provides data for February 2018, while the sub-claim is about the entire year of 2018.]; P3 irrelevant (tier 1) [time: The passage discusses the price index for February 2017, not 2018.]; P4 irrelevant (tier 1) [time: The passage discusses the price index for February 2017, not 2018.]; P5 not_applicable (tier 2) [entity: The passage discusses brand-name prescription drug prices, not all US drug prices.]
SC2 "In 2018, it was the first time in 46 years that US drug prices declined." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 1) [time: The passage provides data for February 2018, while the sub-claim is about the entire year of 2018.]; P2 not_applicable (tier 1) [time: The passage provides data for February 2018, while the sub-claim is about the entire year of 2018.]; P3 irrelevant (tier 1) [time: The passage discusses the price index for February 2017, not 2018.]; P4 irrelevant (tier 1) [time: The passage discusses the price index for February 2017, not 2018.]; P5 not_applicable (tier 2, numbers match) [entity: The passage discusses brand-name prescription drug prices, not all US drug prices.]
```

## av-1130  gold=Refuted  pred=NEE (0.80)  edge=-

**Claim:** Drinking water regularly will kill COVID-19.

- [P1] gold None, tier None: Q: Does Drinking water prevent covid-19 infection?
A: No While staying hydrated by drinking water is important for overall health, it does not prevent coronavirus infection.
- [P2] gold None, tier None: Q: Where can Covid-19 enter and infect the human body?
A: eyes, nose or mouth. From there, the virus can enter your body and infect you.
- [P3] gold None, tier None: Q: Can Covid-19 infect a person only through the mouth?
A: No No can enter through eyes, nose and mouth.

**Cited:** []  **Error:** None

```
SC1 "Drinking water regularly will kill COVID-19." -> NEE (0.80; S=0.00 R=0.20): P1 refutes (tier 4); P2 irrelevant (tier 1); P3 irrelevant (tier 1)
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
SC1 "The U.S. Centers for Disease Control and Prevention (CDC) add deaths from poisoning to their tally of COVID-19 deaths." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 1); P2 irrelevant (tier 2); P3 irrelevant (tier 2, numbers match)
SC2 "The U.S. Centers for Disease Control and Prevention (CDC) add deaths from trauma to their tally of COVID-19 deaths." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 1); P2 irrelevant (tier 2); P3 irrelevant (tier 2, numbers match)
SC3 "The U.S. Centers for Disease Control and Prevention (CDC) add deaths from unintentional injury to their tally of COVID-19 deaths." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 1); P2 irrelevant (tier 2); P3 irrelevant (tier 2, numbers match)
SC4 "The U.S. Centers for Disease Control and Prevention (CDC) fraudulently add deaths from poisoning to their tally of COVID-19 deaths." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 1); P2 irrelevant (tier 2); P3 irrelevant (tier 2, numbers match)
SC5 "The U.S. Centers for Disease Control and Prevention (CDC) fraudulently add deaths from trauma to their tally of COVID-19 deaths." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 1); P2 irrelevant (tier 2); P3 irrelevant (tier 2, numbers match)
SC6 "The U.S. Centers for Disease Control and Prevention (CDC) fraudulently add deaths from unintentional injury to their tally of COVID-19 deaths." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 1); P2 irrelevant (tier 2); P3 irrelevant (tier 2, numbers match)
```

## av-1074  gold=Refuted  pred=NEE (1.00)  edge=-

**Claim:** A charitable hospital in Pakistan charged patients for novel coronavirus tests

- [P1] gold None, tier None: Q: Which hospital is alleged to have done this?
A: Shaukat Khanum Memorial Cancer Hospital and Research Centre
- [P2] gold None, tier None: Q: Did the Shaukat Khanum Memorial Cancer Hospital and Research Centre charge people for free tests?
A: No They have denied the claims.
- [P3] gold irrelevant, tier None: Q: When did Richard A Rothschild file a patent for novel coronavirus tests?
A: May 2020

**Cited:** []  **Error:** None

```
SC1 "A charitable hospital in Pakistan charged patients for novel coronavirus tests" -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 4) [entity: The passage specifies a particular hospital (Shaukat Khanum Memorial Cancer Hospital and Research Centre) rather than a general charitable hospital in Pakistan.]; P2 not_applicable (tier 4) [entity: The passage discusses a specific hospital (Shaukat Khanum Memorial Cancer Hospital and Research Centre) rather than a generic charitable hospital in Pakistan.]; P3 irrelevant (tier 4) [entity: The passage discusses a patent filing by Richard A Rothschild, not a charitable hospital in Pakistan charging patients for coronavirus tests.]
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
SC1 "Consuming ewedu will cure COVID-19." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 3); P2 not_applicable (tier 4) [metric: The passage discusses the prevention of viral reproduction, not a cure for COVID-19.]; P3 irrelevant (tier 2) [entity: The passage discusses zinc and other sources of zinc, not ewedu specifically.]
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
SC1 "COVID-19 cases in the Baranguay UP campus increased." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 2); P2 not_applicable (tier 4) [time: The passage specifies the increase in cases happened on July 28, 2020, rather than by July 31, 2020.]; P3 irrelevant (tier 1); P4 irrelevant (tier 1); P5 irrelevant (tier 2)
SC2 "The SONAgkaisa rally was held in the Baranguay UP campus on July 27, 2020." -> Supported (0.84; S=0.84 R=0.00): P1 supports (tier 2); P2 supports (tier 4); P3 irrelevant (tier 1); P4 irrelevant (tier 1); P5 supports (tier 2)
SC3 "The increase in COVID-19 cases in the Baranguay UP campus is due to the SONAgkaisa rally." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 2); P2 not_applicable (tier 4) [time: The passage specifies the increase in cases happened on July 28, 2020, rather than by July 31, 2020.]; P3 irrelevant (tier 1); P4 irrelevant (tier 1); P5 irrelevant (tier 2)
```

## av-0946  gold=Refuted  pred=NEE (0.64)  edge=-

**Claim:** Data from a Philippine General Hospital claims that there is a correlation between grocery shopping and COVID-19

- [P1] gold None, tier None: Q: Can grocery shopping increase transmission of COVID-19?
A: Yes The US Centers for Disease Control and Prevention (CDC) states in a fact sheet: “The virus is thought to spread mainly from person-to-person… It may be possible that a person can get COVID-19 by touching a surface or object that has t
- [P2] gold None, tier None: Q: Did the Philippine General Hospital claim that there is a correlation between grocery shopping and COVID-19?
A: No In a statement posted on Facebook on April 4, 2020, the hospital said: “There is no such observed trend with our admitted COVID-19 (+) patients acquiring the illness from groceries.
- [P3] gold None, tier None: Q: What did the Philippine General Hospital say about this claim
A: They said that there was no such correlation between their COVID-19 patients and grocery shopping

**Cited:** []  **Error:** None

```
SC1 "Data from a Philippine General Hospital claims there is a correlation between grocery shopping and COVID-19." -> NEE (0.64; S=0.00 R=0.36): P1 not_applicable (tier 1) [entity: The passage discusses the CDC's stance on grocery shopping and COVID-19 transmission, not data from a Philippine General Hospital.]; P2 refutes (tier 4) [quantity: The passage states there is no observed trend of acquiring COVID-19 from groceries, which directly contradicts the claim of a correlation.]; P3 refutes (tier 4) [quantity: The passage states there is no correlation, which directly contradicts the claim's assertion of a correlation.]
```

## av-0471  gold=Refuted  pred=NEE (0.68)  edge=-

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
SC1 "Vijaya Hospital founder's son died" -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 3); P2 not_applicable (tier 3) [entity: The passage mentions Sarath Reddy, who is the son of B. Viswanatha Reddy and grandson of B. Nagi Reddy, but does not specify if he is the son of the Vijaya Hospital founder.]; P3 not_applicable (tier 3) [time: The passage specifies the death occurred on June 19, 2020, while the claim specifies June 21, 2020.]; P4 irrelevant (tier 3)
SC2 "The cause of death was Covid-19" -> NEE (0.68; S=0.32 R=0.00): P1 irrelevant (tier 3, numbers match); P2 not_applicable (tier 3, numbers match) [entity: The passage mentions Sarath Reddy, who is the son of B. Viswanatha Reddy and grandson of B. Nagi Reddy, but does not specify if he is the son of the Vijaya Hospital founder.]; P3 supports (tier 3) [entity: The passage specifies B. Sarath Reddy, while the claim refers to the Vijaya Hospital founder's son. However, it is likely that B. Sarath Reddy is the son of the Vijaya Hospital founder, but this is not explicitly stated in the passage.]; P4 irrelevant (tier 3, numbers match)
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
SC1 "Nigeria's cancer cases are about 15% of all cancer cases in West Africa." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 1) [comparator: The passage provides the total number of cancer cases in Nigeria but does not provide information about the total number of cancer cases in West Africa or the proportion of Nigeria's cases relative to the entire region.]; P2 not_applicable (tier 1) [entity: The passage provides the total number of cancer cases in West Africa but does not specify the number of cases in Nigeria.]; P3 not_applicable (tier 4, numbers match) [entity: The passage discusses a numerical comparison but does not relate to Nigeria's cancer cases or the cancer cases in West Africa.]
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
SC1 "Chloroquine, a Covid-19 drug, would be made available 'almost immediately.'" -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 1) [time: The passage discusses ongoing studies and the FDA's work to determine the efficacy of chloroquine for treating COVID-19, but does not mention immediate availability.]; P2 not_applicable (tier 2) [time: The passage discusses the need for further study and testing before chloroquine can be made available, which implies that it would not be available 'almost immediately'.]; P3 irrelevant (tier 2)
```

## av-0669  gold=Conflicting  pred=Refuted (0.80)  edge=-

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

**Cited:** ['P3']  **Error:** None

```
SC1 "The Influenza vaccine contains potassium chloride." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 1) [entity: The passage does not discuss the Influenza vaccine or any other vaccines.]; P2 irrelevant (tier 3); P3 irrelevant (tier 2) [entity: The passage discusses the MMR vaccine, not the Influenza vaccine.]; P4 irrelevant (tier 1) [entity: The passage discusses the Zoster vaccine, not the Influenza vaccine.]; P5 irrelevant (tier 1) [entity: The passage discusses the Zoster vaccine, not the Influenza vaccine.]
SC2 "The MMRV vaccine contains potassium chloride." -> Refuted (0.80; S=0.00 R=0.80): P1 irrelevant (tier 1) [entity: The passage does not discuss the MMRV vaccine or any other vaccines.]; P2 irrelevant (tier 3); P3 refutes (tier 2); P4 irrelevant (tier 1) [entity: The passage discusses the Zoster vaccine, not the MMRV vaccine.]; P5 irrelevant (tier 1) [entity: The passage discusses the Zoster vaccine, not the MMRV vaccine.]
SC3 "The Varicella vaccine contains potassium chloride." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 1) [entity: The passage does not discuss the Varicella vaccine or any other vaccines.]; P2 irrelevant (tier 3); P3 irrelevant (tier 2) [entity: The passage discusses the MMR vaccine, not the Varicella vaccine.]; P4 irrelevant (tier 1) [entity: The passage discusses the Zoster vaccine, not the Varicella vaccine.]; P5 irrelevant (tier 1) [entity: The passage discusses the Zoster vaccine, not the Varicella vaccine.]
SC4 "The Rotavirus vaccine contains potassium chloride." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 1) [entity: The passage does not discuss the Rotavirus vaccine or any other vaccines.]; P2 irrelevant (tier 3); P3 irrelevant (tier 2) [entity: The passage discusses the MMR vaccine, not the Rotavirus vaccine.]; P4 irrelevant (tier 1) [entity: The passage discusses the Zoster vaccine, not the Rotavirus vaccine.]; P5 irrelevant (tier 1) [entity: The passage discusses the Zoster vaccine, not the Rotavirus vaccine.]
SC5 "The Zoster vaccine contains potassium chloride." -> Supported (1.00; S=1.00 R=0.00): P1 irrelevant (tier 1) [entity: The passage does not discuss the Zoster vaccine or any other vaccines.]; P2 irrelevant (tier 3); P3 irrelevant (tier 2) [entity: The passage discusses the MMR vaccine, not the Zoster vaccine.]; P4 supports (tier 1); P5 supports (tier 1)
```

## av-2552  gold=Conflicting  pred=Refuted (0.76)  edge=-

**Claim:** The antibiotics gentamicin sulfate and polymyxin b are in vaccines and can cause allergic reactions ranging from mild to life-threatening.

- [P1] gold None, tier None: Q: When would a reaction occur for these substances?
A: When someone is severely allergic
- [P2] gold None, tier None: Q: Is gentamicin Sulphate found in vaccines?
A: It is an antibiotic and used in the production of vaccines to stop bacteria growing in them.

Because of this, only trace amounts of these can end up in vaccines
- [P3] gold None, tier None: Q: Is polymyxin B found in vaccines?
A: It is an antibiotic and used in the production of vaccines to stop bacteria growing in them.

Because of this, only trace amounts of these can end up in vaccines

**Cited:** ['P2']  **Error:** None

```
SC1 "The antibiotics gentamicin sulfate and polymyxin b are in vaccines and can cause allergic reactions ranging from mild to life-threatening." -> Refuted (0.76; S=0.00 R=0.76): P1 not_applicable (tier 2) [condition: The passage specifies that a reaction would occur only for those who are severely allergic, whereas the sub-claim does not specify the severity of the allergy.]; P2 refutes (tier 2) [quantity: The passage states that only trace amounts of gentamicin sulfate can end up in vaccines, which is different from the claim's implication that it is present in significant amounts.]; P3 not_applicable (tier 2) [quantity: The passage states that only trace amounts of polymyxin B are found in vaccines, not that it causes allergic reactions ranging from mild to life-threatening.]
```

## av-0679  gold=Conflicting  pred=NEE (1.00)  edge=-

**Claim:** In May 2020 cases, numbers and deaths of COVID-19 were in decline, all over America.

- [P1] gold None, tier None: Q: Were Covid-10 cases & deaths in the US declining in May 2020?
A: Cases, generally were declining
- [P2] gold None, tier None: Q: Were Covid-10 cases & deaths in the US declining in May 2020?
A: Deaths generally were declining.
- [P3] gold None, tier None: Q: Is the general decline in Covid-19 cases and deaths evident in all US states?
A: No Some states are seeing new cases rise and some have 'hot spots'.

**Cited:** []  **Error:** None

```
SC1 "Cases of COVID-19 were in decline in May 2020." -> Supported (1.00; S=1.00 R=0.00): P1 supports (tier 1); P2 irrelevant (tier 1); P3 not_applicable (tier 2)
SC2 "Numbers of deaths due to COVID-19 were in decline in May 2020." -> Supported (1.00; S=1.00 R=0.00): P1 not_applicable (tier 1) [quantity: The passage does not provide information about the number of deaths in May 2020.]; P2 supports (tier 1); P3 not_applicable (tier 2)
SC3 "The decline in cases and deaths of COVID-19 occurred all over America." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 1) [quantity: The passage does not provide information about the geographical extent of the decline.]; P2 irrelevant (tier 1); P3 not_applicable (tier 2) [entity: The passage discusses the variability in case numbers across different states, not a uniform decline.]
```

## av-1792  gold=Conflicting  pred=Supported (1.00)  edge=-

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
SC1 "Contraceptive pills can cause cancer." -> Supported (1.00; S=1.00 R=0.00): P1 supports (tier 1); P2 irrelevant (tier 2) [metric: The passage does not discuss the risk of cancer associated with contraceptive pills.]; P3 not_applicable (tier 2) [entity: The passage discusses a deficiency in Vitamin B17 and its potential to cause cancer, not contraceptive pills.]
```

## av-0497  gold=Conflicting  pred=Refuted (1.00)  edge=-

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
SC1 "Pregnant women are not more susceptible to COVID-19." -> Refuted (1.00; S=0.00 R=1.00): P1 not_applicable (tier 1); P2 not_applicable (tier 1); P3 not_applicable (tier 1) [condition: The passage discusses increased risk for pregnant women with specific conditions, not all pregnant women.]; P4 refutes (tier 1) [quantity: The passage suggests that pregnant women might be at increased risk for severe illness, which contradicts the claim's assertion that they are not more susceptible.]; P5 not_applicable (tier 3) [quantity: The passage states that pregnant women are more likely to develop respiratory complications and be placed on a ventilator, which contradicts the claim that they are not more susceptible.]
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
SC1 "A Madagascan herbal drink called Covid-Organics, is a treatment or a cure, for COVID-19." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 3) [metric: The passage discusses the composition of the drink but does not address whether it is a treatment or cure for COVID-19.]; P2 not_applicable (tier 1) [entity: The passage discusses Artemisia annua, a medicinal plant, rather than the specific Madagascan herbal drink called Covid-Organics.]; P3 not_applicable (tier 1) [entity: The passage discusses Artemisia annua plant extract and artemisinin derivatives, not the specific Madagascan herbal drink called Covid-Organics.]; P4 not_applicable (tier 1) [entity: The passage discusses Artemisia herba-alba, not the specific Madagascan herbal drink called Covid-Organics.]
```

## av-1233  gold=Conflicting  pred=Supported (1.00)  edge=-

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

**Cited:** ['P4']  **Error:** None

```
SC1 "World Health Organization says a 'child's presence in school counts as 'informed consent' for vaccination'." -> Supported (1.00; S=1.00 R=0.00): P1 not_applicable (tier 1) [quantity: The passage discusses WHO's general stance on consent processes but does not specifically mention a child's presence in school as informed consent for vaccination.]; P2 not_applicable (tier 1) [quantity: The passage discusses third-party consent in specific cases, not a child's presence in school as informed consent.]; P3 not_applicable (tier 1) [quantity: The passage describes a process where parents are informed through various means, which is different from the claim that a child's presence in school alone counts as informed consent.]; P4 supports (tier 1)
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
SC1 "More people who wear masks become sick with COVID-19 compared to non-mask wearers" -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 2); P2 irrelevant (tier 2) [comparator: The passage does not compare mask wearers to non-mask wearers in terms of incidence of COVID-19. It only provides the number of people who never used a mask.]; P3 irrelevant (tier 2) [comparator: The passage does not compare mask wearers to non-mask wearers in terms of COVID-19 incidence.]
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

**Cited:** ['P1', 'P5']  **Error:** None

```
SC1 "Dogs can detect the presence of SARS-CoV-2 on humans." -> Supported (0.95; S=0.95 R=0.00): P1 supports (tier 1); P2 not_applicable (tier 2); P3 not_applicable (tier 2); P4 not_applicable (tier 1); P5 supports (tier 1)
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
SC1 "Novel coronavirus is an airborne virus." -> Supported (1.00; S=1.00 R=0.00): P1 supports (tier 1); P2 supports (tier 1); P3 not_applicable (tier 1); P4 not_applicable (tier 1); P5 irrelevant (tier 1)
SC2 "Novel coronavirus remains infectious in the air for 8 hours." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 1, numbers hedge_mismatch) [quantity: The passage states 'up to 3 hours' while the claim states '8 hours'.]; P2 irrelevant (tier 1) [quantity: The passage does not provide a specific duration for how long the virus remains infectious in the air.]; P3 not_applicable (tier 1, numbers hedge_mismatch) [quantity: The passage states that the virus lasts up to 3 hours in the air, whereas the claim states 8 hours.]; P4 not_applicable (tier 1, numbers hedge_mismatch) [quantity: The passage states that the virus lasts up to 3 hours in the air, whereas the claim states 8 hours.]; P5 irrelevant (tier 1, numbers match)
```

## av-0754  gold=Conflicting  pred=Refuted (1.00)  edge=-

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

**Cited:** ['P1', 'P5']  **Error:** None

```
SC1 "Ingredients in this year's flu shots include mercury." -> Refuted (1.00; S=0.00 R=1.00): P1 refutes (tier 1); P2 irrelevant (tier 2); P3 irrelevant (tier 2) [entity: The passage discusses phenol in vaccines but does not mention flu shots specifically.]; P5 irrelevant (tier 1)
SC2 "Ingredients in this year's flu shots include antifreeze." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 1); P2 irrelevant (tier 2); P3 irrelevant (tier 2) [entity: The passage discusses phenol in vaccines but does not mention flu shots specifically.]; P5 irrelevant (tier 1)
SC3 "Ingredients in this year's flu shots include phenol." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 1); P2 irrelevant (tier 2); P3 not_applicable (tier 2) [entity: The passage discusses phenol in vaccines but does not mention flu shots specifically.]; P5 irrelevant (tier 1)
SC4 "Ingredients in this year's flu shots include animal blood." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 1); P2 irrelevant (tier 2); P3 irrelevant (tier 2) [entity: The passage discusses phenol in vaccines but does not mention flu shots specifically.]; P5 irrelevant (tier 1)
SC5 "Ingredients in this year's flu shots include animal viruses." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 1); P2 irrelevant (tier 2); P3 irrelevant (tier 2) [entity: The passage discusses phenol in vaccines but does not mention flu shots specifically.]; P4 not_applicable (tier 2) [entity: The passage discusses the presence of egg proteins rather than animal viruses.]; P5 irrelevant (tier 1)
SC6 "Ingredients in this year's flu shots include formaldehyde." -> Refuted (0.90; S=0.00 R=0.90): P1 irrelevant (tier 1); P2 irrelevant (tier 2); P3 irrelevant (tier 2) [entity: The passage discusses phenol in vaccines but does not mention flu shots specifically.]; P5 refutes (tier 1)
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
SC1 "There is a limit to the number of times one can test for Covid-19." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 2); P2 not_applicable (tier 2) [condition: The passage discusses the downsides of overtesting, including false negatives and false positives, rather than a limit to the number of times one can test.]; P3 not_applicable (tier 1); P4 not_applicable (tier 2) [metric: The passage discusses the benefits of frequent testing rather than a limit to the number of times one can test.]; P5 not_applicable (tier 2) [condition: The passage discusses the downsides of frequent testing, including false negatives and false positives, which are conditions not mentioned in the sub-claim.]
```

## av-1135  gold=Conflicting  pred=Refuted (0.76)  edge=-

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

**Cited:** ['P3']  **Error:** None

```
SC1 "The coronavirus is spreading so fast that it will infect 70% of humanity in 2020." -> Refuted (0.76; S=0.00 R=0.76): P1 not_applicable (tier 2) [quantity: The passage mentions a range of 40-70%, but the claim specifies 70%.]; P2 not_applicable (tier 2) [quantity: The passage mentions 60% of the global population, while the claim states 70%.]; P3 refutes (tier 2) [quantity: The passage mentions about 60% of the world's population, whereas the claim states 70%.]; P4 irrelevant (tier 2); P5 irrelevant (tier 1) [metric: The passage provides the world's population estimate but does not discuss the infection rate of the coronavirus.]
```

## av-0774  gold=NEE  pred=Supported (0.95)  edge=-

**Claim:** Face masks cause inadvertent harm?

- [P1] gold None, tier None: Q: In what setting does the claim say face masks cause inadvertent harm?
A: Breathing over and over exhaled air turns into carbon dioxide, which is why we feel dizzy.
- [P2] gold None, tier None: Q: Is there any data on face masks causing Discomfort and dizziness from breathing resistance of a face mask?
A: Yes A study did look at the various effects of wearing a mask and the corresponding stress on different physiological activities such as breathing,
- [P3] gold None, tier None: Q: What did the study find from face masks and breathing difficulty?
A: the conclusion was that in general increased physical activity leads to more oxygen demand at our tissue level; hence, there could be a less efficient exchange of airflow. But the severity of this also differed from the wearing 
- [P4] gold None, tier None: Q: Are there any other studies?
A: Yes another fascinating study among surgeons who routinely wear the ‘surgical mask’ for operations, there was an increase in heart rates and a decrease in oxygen saturation of their blood, after one hour of putting on this type of mask. But the researchers reported

**Cited:** ['P4']  **Error:** None

```
SC1 "Face masks cause inadvertent harm?" -> Supported (0.95; S=0.95 R=0.00): P1 not_applicable (tier 4) [metric: The passage discusses carbon dioxide buildup, but does not directly address the broader concept of 'inadvertent harm'.]; P2 not_applicable (tier 1); P3 not_applicable (tier 1) [metric: The passage discusses the exchange of airflow and oxygen demand, but does not directly address breathing difficulty or harm caused by face masks.]; P4 supports (tier 1)
```

## av-1077  gold=NEE  pred=Refuted (0.76)  edge=-

**Claim:** Information from Vienna's laboratory studying Covid 19 has found that the vast majority of people who died from Covid had ibuprofen in their system.

- [P1] gold None, tier None: Q: what problems can ibuprofen bring to health?
A: Some medical experts believe ibuprofen’s anti-inflammatory properties could dampen the immune system’s response to fighting off COVID-19.
- [P2] gold None, tier None: Q: is there any scientific link between covid complications and ibuprofen
A: professionals say that there’s no scientific evidence that links ibuprofen and other anti-inflammatory medications with COVID-19 complications.
- [P3] gold irrelevant, tier None: Q: Does WHO recommend had clapping to prevent/kill Covid-19?
A: No Not mentioned on their advice pages

**Cited:** ['P2']  **Error:** None

```
SC1 "Information from Vienna's laboratory studying Covid 19 has found that the vast majority of people who died from Covid had ibuprofen in their system." -> Refuted (0.76; S=0.00 R=0.76): P1 not_applicable (tier 2) [entity: The passage discusses potential health issues related to ibuprofen and COVID-19, but does not address the specific claim about the presence of ibuprofen in the systems of people who died from COVID-19.]; P2 refutes (tier 2); P3 irrelevant (tier 1)
```

## av-0577  gold=NEE  pred=Refuted (0.95)  edge=-

**Claim:** Vitamin D helps protect against COVID-19.

- [P1] gold None, tier None: Q: How can Vitamin D help reduce COVID-19?
A: Vitamin D may strengthen the immune system, particularly of people whose Vitamin D levels are low
- [P2] gold None, tier None: Q: How can Vitamin D help reduce COVID-19?
A: Vitamin D supplements might protect against respiratory infections - particularly in patients who were very vitamin D deficient.
- [P3] gold None, tier None: Q: Is there evidence to suggest that vitamin D could prevent or treat COVID-19?
A: We found no clinical evidence on vitamin D in COVID-19. There was no evidence related to vitamin D deficiency predisposing to COVID-19, nor were there studies of supplementation for preventing or treating COVID-19.
- [P4] gold None, tier None: Q: Could vitamin D help decrease the chance of covid 19?
A: “There are many crackpot claims about miracle cures floating around,” he wrote, “but the science supports the possibility – although not the proof – that Vitamin D may strengthen the immune system, particularly of people whose Vitamin D lev

**Cited:** ['P3']  **Error:** None

```
SC1 "Vitamin D helps protect against COVID-19." -> Refuted (0.95; S=0.00 R=0.95): P1 not_applicable (tier 2); P2 not_applicable (tier 1) [metric: The passage discusses protection against respiratory infections, not specifically against COVID-19.]; P3 refutes (tier 1); P4 not_applicable (tier 2)
```

## av-3210  gold=NEE  pred=Refuted (1.00)  edge=-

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
SC1 "The CDC has said over 98,000 people had non-COVID related deaths because of hospitals that were closed down for non-essential services" -> Refuted (1.00; S=0.00 R=1.00): P1 not_applicable (tier 1) [quantity: The passage reports 87,000 excess deaths, not over 98,000 non-COVID related deaths.]; P2 refutes (tier 1) [quantity: The passage reports about 100,000 non-COVID related deaths, which is less than the claim's 'over 98,000'.]; P3 irrelevant (tier 4)
```

## av-2885  gold=NEE  pred=Refuted (0.80)  edge=-

**Claim:** A Biology Experiment By 9th Grade Students Reveals A Dark Truth About Wi-Fi & Gains The Attention Of Scientists

- [P1] gold None, tier None: Q: What happened in the experiment?
A: Some students in Denmark did a school experiment and found cress growing near wi-fi routers went brown.
Apparently the researchers (some 15-year-old schoolchildren, in a classroom experiment in Denmark), decided to run the experiment after noticing they had tro
- [P2] gold None, tier None: Q: What did experts think of the experiment?
A: The suggestion by scientists interviewed about the research is that routers give out heat, and this probably dried out the cress in the rooms with the routers in, so equivalent water was not enough for them.

There have been suggestions that the light 
- [P3] gold None, tier None: Q: Did a biology experiment by ninth grade students reveal a "dark truth" about the dangers of Wi-Fi?
A: No, that is not clear: The study was conducted as a classroom experiment without the proper scientific controls of a professional lab experiment. The girls take 400 seeds and separated them out a

**Cited:** ['P3']  **Error:** None

```
SC1 "A biology experiment was conducted by 9th grade students." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 2) [time: The passage discusses an experiment conducted in Denmark, but the time is not specified as 2017.]; P2 irrelevant (tier 2); P3 not_applicable (tier 2)
SC2 "The experiment reveals a dark truth about Wi-Fi." -> Refuted (0.80; S=0.00 R=0.80): P1 not_applicable (tier 2) [time: The passage discusses an experiment conducted in Denmark, but the time is not specified as 2017.]; P2 irrelevant (tier 2); P3 refutes (tier 2)
SC3 "The experiment gains the attention of scientists." -> Refuted (0.80; S=0.00 R=0.80): P1 not_applicable (tier 2) [time: The passage discusses an experiment conducted in Denmark, but the time is not specified as 2017.]; P2 irrelevant (tier 2); P3 refutes (tier 2)
```

## av-1699  gold=NEE  pred=Refuted (0.99)  edge=-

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
SC1 "Alkaline foods reduce the risk of cancer." -> Refuted (0.99; S=0.00 R=0.99): P1 refutes (tier 2); P2 refutes (tier 1); P3 irrelevant (tier 1)
```
