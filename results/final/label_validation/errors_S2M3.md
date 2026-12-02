# Errors: S2M3

## av-0328  gold=Supported  pred=NEE (1.00)  edge=topical_distractor

**Claim:** Bonnie Henry issued advice about living with the threat of Covid-19.

- [P1] gold not_applicable, tier 1: Q: Is Bonnie Henry qualified to give sound medical advice
A: Yes Dr. Bonnie Henry, MD MPH FRCPC, Deputy Provincial Health Officer for the Province of British Columbia, and Associate Professor, UBC School of Population of Public Health, is a specialist in Public Health and Preventive Medicine and is 
- [P2] gold supports, tier 2, decisive: Q: Has Bonnie Henry made any statements concerning the Covid-19 pandemic
A: Yes An example is when she made a statement about the easing of restrictions imposed due to the pandemic
- [P3] gold irrelevant, tier 2: Q: What percentage of world's Covid-19 cases are from USA?
A: about 25%

**Cited:** []  **Error:** None

```
SC1 "Bonnie Henry issued advice about living with the threat of Covid-19." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 2) [metric: The passage describes Henry's credentials and roles. It does not mention any advice she gave about living with the threat of Covid-19.]; P2 not_applicable (tier 2) [time: The passage covers a statement about easing restrictions, apparently from 2022 per the URL, not advice about living with the threat of Covid-19 around July 2020.]; P3 irrelevant (tier 2) [entity: The passage gives the US share of global Covid-19 cases. It does not mention Bonnie Henry or any advice she issued.]
```

## av-0702  gold=Supported  pred=NEE (1.00)  edge=topical_distractor

**Claim:** No single Covid-19 research has been sponsored in Nigeria

- [P1] gold not_applicable, tier 2: Q: Is there significant vaccine research in Nigeria?
A: There is no significant research and development activity in the country.
- [P2] gold not_applicable, tier 2: Q: Is there significant vaccine research in Nigeria?
A: Nigeria relies on imported active pharmaceutical ingredients as well as equipment used in drug manufacturing.
- [P3] gold irrelevant, tier 1: Q: Have there been confirmed cases of COVID-19 in children?
A: Yes There has been confirmed cases of COVID-19 in children.

**Cited:** []  **Error:** None

```
SC1 "No single Covid-19 research study has been sponsored in Nigeria." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 2) [metric: The passage covers general vaccine R&D activity in Nigeria and says there is none of significance. It does not address the number of sponsored Covid-19 research studies, and 'no significant' is not the same as 'not a single one'.]; P2 irrelevant (tier 2) [metric: The passage covers Nigeria's dependence on imported drug ingredients and equipment. It says nothing about whether any Covid-19 research has been sponsored.]; P3 irrelevant (tier 1) [entity: The passage is about COVID-19 cases in children, not about sponsored COVID-19 research in Nigeria.]
```

## av-1162  gold=Supported  pred=NEE (0.80)  edge=multi_part,partial_support

**Claim:** HHS has designated the coronavirus test as an essential health benefit. That means, by definition, it's covered in the private health insurance of every American, as well as covered by Medicare and Medicaid.

- [P1] gold supports, tier 1: Q: Does Medicare cover the Corona test?
A: Yes Medicare Part B (Medical Insurance) covers a test to see if you have coronavirus (officially called coronavirus disease 2019 or COVID-19).
- [P2] gold supports, tier 1: Q: Does Medicaid cover the corona test?
A: Yes “Our new code will help encourage doctors and laboratories to use these essential tests for patients who need them. At the same time, we are providing critical information to our 130 million beneficiaries, many of whom are understandably wondering what 
- [P3] gold supports, tier 3: Q: Is a corona test covered in the private health insurance of every American
A: Yes We are taking decisive action to help prevent the spread of this disease, to ensure that people have coverage for and access to needed testing, and to help patients who are infected receive the care and treatment th

**Cited:** []  **Error:** None

```
SC1 "HHS has designated the coronavirus test as an essential health benefit." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 1) [metric: Passage does not mention any essential health benefit designation by HHS.]; P2 not_applicable (tier 1) [metric: The passage describes CMS creating a billing code and calls the tests 'essential'. It does not say HHS designated the test an essential health benefit.]; P3 irrelevant (tier 3) [entity: The passage does not mention HHS or any essential health benefit designation.]
SC2 "The coronavirus test is covered by the private health insurance of every American." -> NEE (0.80; S=0.20 R=0.00): P1 irrelevant (tier 1) [entity: Passage covers only Medicare, not private insurance.]; P2 irrelevant (tier 1) [entity: The passage does not mention private health insurance.]; P3 supports (tier 3)
SC3 "The coronavirus test is covered by Medicare." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 1) [time: Archived page from 2021, not as of 2020-03-04; it also does not tie coverage to an essential health benefit designation.]; P2 not_applicable (tier 1) [metric: The passage says CMS is giving its 130 million beneficiaries information about coverage. It never explicitly states that Medicare covers the test.]; P3 irrelevant (tier 3) [entity: The passage does not discuss Medicare.]
SC4 "The coronavirus test is covered by Medicaid." -> Supported (0.60; S=0.60 R=0.00): P1 irrelevant (tier 1) [entity: Passage covers only Medicare, not Medicaid.]; P2 supports (tier 1); P3 irrelevant (tier 3) [entity: The passage does not discuss Medicaid.]
```

## av-0336  gold=Supported  pred=Conflicting (0.55)  edge=multi_part

**Claim:** South Africa has expertise in the development and trial of a range of vaccines.

- [P1] gold supports, tier 1, decisive: Q: Has South Africa developed vaccines?
A: But there is only one locally developed human vaccine, The vaccine, developed by a team mostly from UCT, aimed to protect people against a strain of HIV. .
- [P2] gold supports, tier 1, decisive: Q: What other experience does South Africa have in vaccine development?
A: They have developed a technology package for the manufacture of Haemophilus influenzae type b (Hib) conjugate vaccine, and the institute is currently developing a vaccine against group b strep, or GBS. This bacterium is usual
- [P3] gold supports, tier 1, decisive: Q: Is South African president Ramaphosa correct about country’s ability to make vaccines?
A: South Africa has a history of producing human vaccines, though since the early 2000s it has not manufactured vaccines start to finish, largely due to cost.
The country has the expertise to develop vaccines, 

**Cited:** ['P1', 'P2', 'P3']  **Error:** None

```
SC1 "South Africa has expertise in the development of a range of vaccines." -> Conflicting (0.55; S=0.92 R=0.55): P1 refutes (tier 1); P2 supports (tier 1); P3 supports (tier 1)
SC2 "South Africa has expertise in the trial of a range of vaccines." -> Supported (0.75; S=0.75 R=0.00): P1 irrelevant (tier 1) [metric: The passage discusses vaccine development, not expertise in vaccine trials.]; P2 not_applicable (tier 1) [metric: The passage counts clinical trials in general and does not say they are vaccine trials or speak to expertise in vaccine trials specifically.]; P3 supports (tier 1)
```

## av-0105  gold=Supported  pred=NEE (0.88)  edge=comparison,low_reliability_only,multi_part

**Claim:** Sweden, despite never having had lockdown, has a lower COVID-19 death rate than Spain, Italy, and the United Kingdom.

- [P1] gold not_applicable, tier 4: Q: What was the death rate in Sweden as a result of COVID-19?
A: 56.66 deaths per 100,000 inhabitants.
- [P2] gold not_applicable, tier 4: Q: What was the death rate in Spain as a result of COVID-19?
A: 61.17 deaths per 100,000 inhabitants.
- [P3] gold not_applicable, tier 4: Q: What was the death rate in Italy as a result of COVID-19?
A: 58.27 deaths per 100,000 inhabitants.
- [P4] gold not_applicable, tier 4: Q: What was the death rate in the U.K. as a result of COVID-19?
A: 70.10 deaths per 100,000 inhabitants.
- [P5] gold supports, tier 4: Q: Which countries in the E.U. plus Switzerland, Norway, and the U.K. had a localized or national lockdown?
A: Belgium, U.K.,Spain, Italy, France, Ireland, Netherlands, Switzerland, Luxembourg, Portugal, Romania, Germany, Denmark, Austria, Bulgaria, Hungery, Slovenia, Finland, Norway, Estonia, Polan

**Cited:** []  **Error:** None

```
SC1 "Sweden never had a COVID-19 lockdown." -> NEE (0.88; S=0.12 R=0.00): P1 irrelevant (tier 4) [metric: The passage gives only a death rate and says nothing about whether Sweden had a lockdown.]; P2 irrelevant (tier 4) [other: The passage does not mention Sweden or any lockdown.]; P3 irrelevant (tier 4) [entity: The passage does not mention Sweden or lockdowns.]; P4 irrelevant (tier 4) [other: The passage says nothing about Sweden's lockdown policy.]; P5 supports (tier 4)
SC2 "Sweden has a lower COVID-19 death rate than Spain." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 4) [comparator: The passage gives no figure for Spain, so there is nothing to compare against.]; P2 not_applicable (tier 4) [comparator: The passage gives Spain's death rate only, with no figure for Sweden, so no comparison can be made.]; P3 irrelevant (tier 4) [entity: The passage gives only Italy's death rate, with nothing on Sweden or Spain.]; P4 irrelevant (tier 4) [entity: The passage gives only a UK figure, nothing for Sweden or Spain.]; P5 irrelevant (tier 4) [metric: Passage only lists lockdown countries; no death rates.]
SC3 "Sweden has a lower COVID-19 death rate than Italy." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 4) [comparator: The passage gives no figure for Italy, so there is nothing to compare against.]; P2 irrelevant (tier 4) [entity: The passage covers only Spain, not Sweden or Italy.]; P3 not_applicable (tier 4) [entity: The passage gives Italy's rate alone, with no figure for Sweden to compare against, and no date.]; P4 irrelevant (tier 4) [entity: The passage gives only a UK figure, nothing for Sweden or Italy.]; P5 irrelevant (tier 4) [metric: Passage only lists lockdown countries; no death rates.]
SC4 "Sweden has a lower COVID-19 death rate than the United Kingdom." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 4) [comparator: The passage gives no figure for the United Kingdom, so there is nothing to compare against.]; P2 irrelevant (tier 4) [entity: The passage covers only Spain, not Sweden or the United Kingdom.]; P3 irrelevant (tier 4) [entity: The passage does not mention Sweden or the UK.]; P4 not_applicable (tier 4) [comparator: The passage gives the UK death rate but no figure for Sweden, so no comparison can be made.]; P5 irrelevant (tier 4) [metric: Passage only lists lockdown countries; no death rates.]
```

## av-0622  gold=Supported  pred=NEE (0.60)  edge=multi_part,partial_support,topical_distractor

**Claim:** A German Shephard dog in New York state, USA was the first domesticated dog in the United States to test positive for Covid-19 infection.

- [P1] gold not_applicable, tier 2: Q: Can animals catch COVID-19?
A: Yes Recent reports of SARS-CoV-2 infecting creatures such as monkeys, dogs, ferrets, domestic cats and even a tiger have raised the possibility that the pathogen could plague other species—including, perhaps, ones already imperiled by other, non-infectious threats.
- [P2] gold supports, tier 2: Q: Did a dog test positive for COVID-19?
A: Yes The Department of Agriculture’s (USDA) National Veterinary Services Laboratories confirmed earlier this week that a case of COVID-19 has infected a German shepherd in New York.

The dog was tested after it displayed signs of a respiratory infection. Ad
- [P3] gold irrelevant, tier 4: Q: How many deaths has there been from Covid-19 in United States?
A: 572,200

**Cited:** []  **Error:** None

```
SC1 "A German Shepherd dog in New York state, USA was the first domesticated dog in the United States to test positive for Covid-19 infection." -> NEE (0.60; S=0.40 R=0.00): P1 not_applicable (tier 2) [entity: The passage mentions dog infections generally but not a German Shepherd in New York or which dog was first in the US.]; P2 supports (tier 2); P3 irrelevant (tier 4) [entity: The passage reports US human Covid-19 deaths and says nothing about dogs or a German Shepherd testing positive.]
```

## av-3226  gold=Supported  pred=NEE (0.48)  edge=multi_part

**Claim:** US President Donald Trump following his positive diagnosis of COVID-19, was given treatment developed from the use of fetal tissue, made by the company Regeneron.

- [P1] gold supports, tier 2, decisive: Q: Was Trump given a Covid-19 treatment made by Regeneron?
A: Yes The President's physician, Sean Conley, said in a statement that Mr Trump "remains fatigued but in good spirits" after receiving an intravenous dose of Regeneron Pharmaceuticals' dual antibody.
- [P2] gold not_applicable, tier 2: Q: What is Regenron's Covid-19  dual antibody?
A: REGN-COV2
- [P3] gold not_applicable, tier 3: Q: How was REGN-COV2 developed?
A: To develop REGN-COV2, Regeneron scientists evaluated thousands of fully-human antibodies produced by the company's VelocImmune® mice, which have been genetically modified to have a human immune system, as well as antibodies identified from humans who have recovered
- [P4] gold not_applicable, tier 2: Q: What were the antibodies tested with?
A: These antibodies were then tested against a replica of COVID-19 that was present in what is called a “cell line,” meant to simulate the virus' effect on the human body.
- [P5] gold supports, tier 2, decisive: Q: What cell lines were used?
A: The effectiveness of the antibody therapy was tested by employing a fetal tissue cell line from the 1980s widely used in biomedical research, according to Regeneron Pharmaceuticals, its manufacturer. The cell line is old enough that it would fall outside restrictions

**Cited:** []  **Error:** None

```
SC1 "After testing positive for COVID-19, US President Donald Trump was given a treatment made by the company Regeneron." -> Supported (0.89; S=0.89 R=0.00): P1 supports (tier 2); P2 not_applicable (tier 2); P3 irrelevant (tier 3) [entity: The passage describes how REGN-COV2 was developed. It never mentions Trump receiving the treatment.]; P4 irrelevant (tier 2) [other: The passage describes how the antibodies were tested and does not say that Trump received a Regeneron treatment.]; P5 supports (tier 2)
SC2 "The Regeneron treatment given to Donald Trump for COVID-19 was developed from the use of fetal tissue." -> NEE (0.48; S=0.52 R=0.24): P1 irrelevant (tier 2) [metric: Passage does not discuss how the treatment was developed or any use of fetal tissue.]; P2 not_applicable (tier 2) [metric: The passage names the treatment but says nothing about how it was developed or whether fetal tissue was used.]; P3 refutes (tier 3); P4 not_applicable (tier 2) [metric: The passage covers the testing step (a cell line), not whether the treatment was developed from fetal tissue. It does not say where the cell line came from.]; P5 supports (tier 2)
```

## av-2439  gold=Supported  pred=Conflicting (0.60)  edge=multi_part,partial_support

**Claim:** America’s life expectancy has declined for the last three years in a row, the first time in a hundred years, because of surges in suicides and drug overdoses.

- [P1] gold refutes, tier 1, decisive: Q: What was the life expectancy in 2014, 2015, 2016 and 2017?
A: 2014: 78.9 years

2015: 78.7 years

2016: 78.7 years

2017: 78.6 years
- [P2] gold supports, tier 1: Q: Is that the first time in a 100 years?
A: That was the first time such a three-year stretch had occurred since the flu pandemic a century ago, the CDC said. So, he’s right about it being "100 years" since something similar happened.
- [P3] gold supports, tier 1: Q: What causes of death have caused the decline in life expectancy?
A: A CDC report cited three causes of death that have contributed to the decline in life expectancy: drug overdoses and suicides, as Yang said, but also chronic liver disease. (The CDC said chronic liver disease may be caused by bot

**Cited:** ['P1', 'P2']  **Error:** None

```
SC1 "US life expectancy has declined for three years in a row." -> Conflicting (0.60; S=0.60 R=0.60): P1 refutes (tier 1); P2 supports (tier 1); P3 not_applicable (tier 1)
SC2 "This is the first three-year consecutive decline in US life expectancy in a hundred years." -> Supported (0.35; S=0.80 R=0.45): P1 refutes (tier 1); P2 supports (tier 1); P3 irrelevant (tier 1) [other: The passage says nothing about how this decline compares historically or about a hundred-year span.]
SC3 "The decline in US life expectancy is caused by surges in suicides." -> Supported (0.75; S=0.75 R=0.00): P1 irrelevant (tier 1) [metric: The passage gives only life expectancy values and says nothing about causes such as suicides.]; P2 irrelevant (tier 1) [other: Passage does not discuss the causes of the decline.]; P3 supports (tier 1)
SC4 "The decline in US life expectancy is caused by surges in drug overdoses." -> Supported (0.75; S=0.75 R=0.00): P1 irrelevant (tier 1) [metric: The passage gives only life expectancy values and says nothing about causes such as drug overdoses.]; P2 irrelevant (tier 1) [other: Passage does not discuss drug overdoses.]; P3 supports (tier 1)
```

## av-1424  gold=Supported  pred=NEE (0.87)  edge=entity_version_mismatch,low_reliability_only,multi_part,partial_support,topical_distractor

**Claim:** Hong Kong uses AI technology using facial recognition to identify protesters if they so much as do anything on the street, so they can follow up with them and detain them later.

- [P1] gold not_applicable, tier 2: Q: Does Hong Kong use facial recognition in public places?
A: Yes Facial recognition is a key part of China’s drive to become a world leader in AI technology by 2030,
- [P2] gold supports, tier 4: Q: Does Hong Kong use facial recognition to identify and prosecute protestors?
A: Hong Kong authorities have implemented tracking methods in an attempt to curtail civil unrest by tracking protestors via facial recognition cameras and their cell phones.
- [P3] gold irrelevant, tier 1: Q: Can you hold your breath for 10 seconds if you have Covid-19?
A: It is possible to have no symptoms but still be positive for Covid-19. Therefore if a person could hold their breath for ten seconds before contracting covid 19, it is possible that they would still be able to do so even with Covid 

**Cited:** []  **Error:** None

```
SC1 "Hong Kong uses AI technology using facial recognition to identify protesters if they so much as do anything on the street, so they can follow up with them and detain them later." -> NEE (0.87; S=0.13 R=0.00): P1 not_applicable (tier 2) [entity: The passage is about China's broad push for facial recognition and AI leadership (the Megvii IPO context). It does not describe Hong Kong authorities using facial recognition to identify, track or detain protesters.]; P2 supports (tier 4); P3 irrelevant (tier 1) [other: The passage is about Covid-19 symptoms and breath-holding, not about Hong Kong facial recognition surveillance of protesters.]
```

## av-0733  gold=Refuted  pred=Supported (0.85)  edge=quantity_mismatch,topical_distractor

**Claim:** New Coronavirus antibody tests by Swiss pharmaceutical company Roche are 100% accurate.

- [P1] gold not_applicable, tier 1: Q: What is the Roche test?
A: Elecsys Anti-SARS-CoV-2 serology assay is intended for the detection of IgM and IgG
antibodies to SARS-CoV-2 in human serum and plasma.
- [P2] gold refutes, tier 1, decisive: Q: Were the results 100% accurate?
A: No. In conclusion, the Elecsys Anti-SARS-CoV-2 assay gave a specificity of 100% (95%CI
99.1-100) in this evaluation; the manufacturer reported a specificity of 99.81% (95%CI
99.65-99.91).
In this evaluation, the overall sensitivity of the Elecsys Anti-SARS-CoV-2
- [P3] gold irrelevant, tier 1: Q: What Is COVID-19?
A: COVID-19 is a new strain of coronavirus

**Cited:** ['P2']  **Error:** None

```
SC1 "Roche's new coronavirus antibody tests are 100% accurate." -> Supported (0.85; S=0.85 R=0.00): P1 not_applicable (tier 1) [metric: The passage only describes what the test is meant to detect. It reports no accuracy, sensitivity or specificity figures.]; P2 supports (tier 1, numbers match); P3 irrelevant (tier 1) [entity: The passage only defines COVID-19. It does not mention Roche or antibody test accuracy.]
```

## av-0494  gold=Refuted  pred=NEE (1.00)  edge=condition_mismatch

**Claim:** A grocery store worker who wore a mask for hours at a time got a lung infection (pleurisy,) from “breathing in her own bacteria”.

- [P1] gold not_applicable, tier 2: Q: What is pluerisy?
A: Pleurisy is swelling (inflammation) of the thin layers of tissue (pleura) covering the lungs and the chest wall.
- [P2] gold not_applicable, tier 2: Q: What causes pleurisy?
A: In young, healthy people, an infection of the lower respiratory system by a virus or bacteria may cause pleurisy. Pleurisy usually lasts a few days to 2 weeks. In very rare cases, the virus or bacteria may spread and cause pleurisy in others.

Other causes of pleurisy inc
- [P3] gold not_applicable, tier 4: Q: Can you catch a virus by breathing in your own bacteria?
A: No you would be breathing in a virus you already have.

**Cited:** []  **Error:** None

```
SC1 "A grocery store worker who wore a mask for hours at a time got a lung infection (pleurisy) from breathing in her own bacteria." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 3) [entity: The passage only defines pleurisy as inflammation of the pleura. It does not discuss the grocery store worker, mask wearing, or breathing in one's own bacteria as a cause.]; P2 not_applicable (tier 2) [entity: The passage lists general causes of pleurisy. It does not discuss the grocery store worker, mask wearing, or breathing in one's own bacteria.]; P3 not_applicable (tier 4) [other: The passage gives a generic Q&A about catching a virus from your own bacteria. It does not address the grocery worker, mask wearing, pleurisy, or bacterial lung infection.]
```

## av-0768  gold=Refuted  pred=NEE (0.52)  edge=comparison,multi_part,partial_support,quantity_mismatch

**Claim:** The risk of death from COVID-19 is vastly less than the risk of death from driving your car home in the United States. There are about 36,000 automotive deaths per year, as compared to 36 so far this year [13 March 2020] for COVID-19.

- [P1] gold supports, tier 2: Q: How many automotive deaths are predicted in the United States for 2020?
A: 36,600

The National Safety Council (NSC) estimate of total motor-vehicle deaths in the first six months of 2020 is 18,300.
[Full year estimate = 18,300 x 2 = 36,600]
- [P2] gold refutes, tier 2, decisive: Q: How many people have died as a result of COVID-19 in the United States as of 13 March 2020?
A: 43
- [P3] gold not_applicable, tier 2: Q: In March 2020 how many people were health experts predicting would die as a result of COVID-19 in the United States?
A: As many as 200,000 to 1.7 million people could die.
- [P4] gold not_applicable, tier 2: Q: In March 2020 how many people were health experts predicting would die as a result of COVID-19 in the United States?
A: Best case scenario (0.1% fatality ratio): 327 people
Worst case scenario (1% fatality ratio): 1.635 million people
- [P5] gold not_applicable, tier 2: Q: Does the U.S Congress predict how much of the U.S population will get Covid?
A: one-third of the U.S,

**Cited:** []  **Error:** None

```
SC1 "In the United States, the risk of death from COVID-19 is vastly less than the risk of death from driving one's car home." -> NEE (0.52; S=0.00 R=0.48): P1 irrelevant (tier 1) [entity: The passage gives only motor-vehicle death counts. It says nothing about COVID-19 death risk, so no comparison can be drawn.]; P2 not_applicable (tier 2) [comparator: The passage gives only a COVID-19 death count. It makes no comparison with the risk of death from driving.]; P3 refutes (tier 2); P4 not_applicable (tier 2) [metric: The passage gives projected death scenarios, not a comparison of actual death risk with driving.]; P5 not_applicable (tier 2) [metric: Passage gives a projection of infections, not a comparison of death risk against driving.]
SC2 "There are about 36,000 automotive deaths per year in the United States." -> Supported (0.85; S=0.85 R=0.00): P1 supports (tier 1, numbers match); P2 irrelevant (tier 2) [entity: The passage does not mention automotive deaths.]; P3 irrelevant (tier 2) [entity: Passage does not discuss automotive deaths.]; P4 irrelevant (tier 2) [entity: The passage does not mention automotive deaths.]; P5 irrelevant (tier 2) [entity: Passage does not mention automotive deaths.]
SC3 "As of 13 March 2020 there had been 36 COVID-19 deaths so far that year in the United States." -> NEE (0.52; S=0.00 R=0.48): P1 irrelevant (tier 1) [entity: The passage does not mention COVID-19 deaths.]; P2 refutes (tier 2, numbers contradicts); P3 not_applicable (tier 2) [metric: Passage gives projected future deaths, not the actual deaths to date.]; P4 not_applicable (tier 2) [metric: The passage gives projected deaths, not the actual year-to-date death count as of 13 March.]; P5 not_applicable (tier 2) [metric: Passage discusses projected cases, not the death count as of 13 March 2020.]
```

## av-0729  gold=Refuted  pred=NEE (0.52)  edge=condition_mismatch,multi_part,topical_distractor

**Claim:** Chinese are not taking any medicine or vaccine of coronavirus and are treating themselves at their homes with heat. They take hot steam, do hot gargles, and have hot tea four times a day each. This kills the virus in 4 days and they are free of coronavirus on 5th day.

- [P1] gold not_applicable, tier 1: Q: What is the WHO recommendation for other forms of medication for COVID-19
A: WHO does not recommend self-medication with any medicines, including antibiotics, as a prevention or cure for COVID-19
- [P2] gold not_applicable, tier 2: Q: Has steam or drinking hot water been known to cure the coronavirus
A: “It is very simply not true that you can prevent viral infection by drinking water, if for no other reason than the main method of transmission for coronavirus appears to be droplets landing on surfaces, not virus stuck in your
- [P3] gold irrelevant, tier 4: Q: Have any medical personnel commented on the claim?
A: The Chief Quality Officer and Chief of Infectious Diseases from the University of Maryland, Dr Faheem Younus tweeted

Most young patients with Coronavirus will be able to hold their breaths for much longer than 10 seconds. And many elderly wit

**Cited:** []  **Error:** None

```
SC1 "Chinese people are not taking any medicine or vaccine for coronavirus and are treating themselves at home with heat." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 1) [other: The passage says nothing about what Chinese people are doing to treat coronavirus.]; P2 irrelevant (tier 2) [entity: The passage does not discuss what Chinese people are doing to treat coronavirus.]; P3 irrelevant (tier 4) [other: The passage is about a breath-holding self-test, not about Chinese people's medicine use or home heat treatment.]
SC2 "Chinese people treat coronavirus at home by taking hot steam, hot gargles and hot tea four times a day each." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 1) [other: The passage does not describe any Chinese home treatment regimen.]; P2 irrelevant (tier 2) [entity: The passage does not describe any Chinese home treatment regimen.]; P3 irrelevant (tier 4) [other: The passage does not discuss the steam, gargle or tea regimen.]
SC3 "Taking hot steam, hot gargles and hot tea four times a day each kills the coronavirus in 4 days." -> NEE (0.52; S=0.00 R=0.48): P1 not_applicable (tier 1) [entity: The passage addresses self-medication with medicines in general, not heat remedies such as steam, gargles or tea, and gives no evidence on whether they kill the virus.]; P2 refutes (tier 2); P3 irrelevant (tier 4) [other: The passage does not address whether heat kills the virus.]
SC4 "People following the heat regimen of hot steam, hot gargles and hot tea four times a day each are free of coronavirus on the 5th day." -> NEE (0.56; S=0.00 R=0.44): P1 not_applicable (tier 1) [entity: The passage covers self-medication in general, not the heat regimen, and says nothing about recovery by day 5.]; P2 refutes (tier 2); P3 irrelevant (tier 4) [other: The passage does not address recovery after a heat regimen.]
```

## av-0275  gold=Conflicting  pred=NEE (0.42)  edge=condition_mismatch

**Claim:** A study finds a diet heavy with kimchi—spiced fermented cabbage and other vegetables—helps lower South Korea's COVID-19 fatalities.

- [P1] gold not_applicable, tier 2: Q: Has there been a study on the consumption of fermented vegetables and COVID-19 mortality?
A: Yes A study titled 'Association between consumption of fermented vegetables and COVID-19 mortality at a country level in Europe'
- [P2] gold refutes, tier 2, decisive: Q: Is Korea mentioned in the study on the consumption of fermented vegetables and COVID-19 mortality report?
A: No The study is focused in Europe.
- [P3] gold refutes, tier 2, decisive: Q: Could the study be extrapolated to Korea?
A: No Our study was restricted to European countries, so its results cannot be extrapolated to other regions
- [P4] gold not_applicable, tier 2: Q: Could the study be extrapolated to Korea?
A: However, other regions with low COVID-19 mortality also exhibit a large consumption of fermented foods.
In Asia, fermented vegetables are highly consumed (31-34).
- [P5] gold not_applicable, tier 2: Q: Can this study be relied upon?
A: No This article is a preprint and has not been peer-reviewed [what does this mean?]. It reports new medical research that has yet to be evaluated and so should not be used to guide clinical practice.

**Cited:** []  **Error:** None

```
SC1 "A study finds that a diet heavy in kimchi (spiced fermented cabbage and other vegetables) helps lower COVID-19 fatalities in South Korea." -> NEE (0.42; S=0.40 R=0.58): P1 not_applicable (tier 2) [entity: The passage concerns fermented vegetables in general across European countries, not a kimchi-heavy diet in South Korea. It also reports no direction or size of effect.]; P2 refutes (tier 2); P3 refutes (tier 2); P4 supports (tier 2); P5 irrelevant (tier 2) [other: The passage is only a generic preprint disclaimer. It reports no findings about kimchi, diet or COVID-19 fatalities.]
```

## av-2256  gold=Conflicting  pred=NEE (1.00)  edge=multi_part,partial_support,topical_distractor

**Claim:** People catching and spreading chickenpox have been vaccinated.

- [P1] gold supports, tier 1: Q: Can you catch chicken pox after vaccination?
A: Yes A case-control study conducted from 1997 to 2003 showed that 1 dose of vaccine was 97% effective in the first year after vaccination and 86% effective in the second year. From the second to eighth year after vaccination, the vaccine effectivenes
- [P2] gold not_applicable, tier 1: Q: After the vaccine for chickenpox rolled out did cases drop?
A: Yes From 1995 to 2001, chickenpox hospitalizations declined by 72 percent and deaths, among those 50 years old and younger, decreased by 75% or more.
- [P3] gold irrelevant, tier 4: Q: Have there been reports of people going to ERs with fungal lung infections from wearing masks?
A: No There are no news reports on people going to ERs with fungal lung infections from wearing masks.

**Cited:** []  **Error:** None

```
SC1 "People who catch chickenpox have been vaccinated." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 1); P2 not_applicable (tier 1) [metric: The passage reports population-level declines in hospitalizations and deaths. It does not give the vaccination status of the people who catch chickenpox.]; P3 irrelevant (tier 4) [entity: The passage is about fungal lung infections from wearing masks, not chickenpox or vaccination.]
SC2 "People who spread chickenpox have been vaccinated." -> NEE (1.00; S=0.00 R=0.00): P1 irrelevant (tier 1) [metric: Passage does not discuss transmission or spreading of chickenpox by vaccinated people.]; P2 not_applicable (tier 1) [metric: The passage says nothing about the vaccination status of people who spread chickenpox. It only reports population-level outcome declines.]; P3 irrelevant (tier 4) [entity: The passage is about fungal lung infections from wearing masks, not chickenpox spread or vaccination.]
```

## av-0358  gold=Conflicting  pred=Refuted (0.80)  edge=entity_version_mismatch

**Claim:** The US Centers for Disease Control and Prevention has said that bubonic plague can be spread through cough droplets.

- [P1] gold not_applicable, tier 1: Q: What information about the spread of the bubonic plague has the US Centers for Disease Control and Prevention (CDC) released?
A: The bite of an infected flea causes the infection to spread.
- [P2] gold not_applicable, tier 1: Q: If left untreated, can the bubonic plague form into another disease?
A: Yes The pneumonic plague is another form of the disease which can develop from untreated bubonic plague.
- [P3] gold refutes, tier 1, decisive: Q: How does the pneumonic plague spread?
A: Pneumonic plague may develop from inhaling infectious droplets or may develop from untreated bubonic or septicemic plague after the bacteria spread to the lungs. The pneumonia may cause respiratory failure and shock. Pneumonic plague is the most serious fo

**Cited:** ['P1', 'P3']  **Error:** None

```
SC1 "The US Centers for Disease Control and Prevention has said that bubonic plague can be spread through cough droplets." -> Refuted (0.80; S=0.00 R=0.80): P1 refutes (tier 1); P2 not_applicable (tier 1) [metric: The passage covers bubonic plague progressing to pneumonic plague, not its transmission route. It says nothing about cough droplets.]; P3 refutes (tier 1)
```

## av-3522  gold=Conflicting  pred=Refuted (0.74)  edge=condition_mismatch,topical_distractor

**Claim:** Face masks cause hypoxia.

- [P1] gold refutes, tier 2, decisive: Q: Do masks cause oxygen restriction in healthy individuals?
A: No Masks are worn all day by medical professionals in hospital settings without issue,   The masks are designed to be breathed through and there is no evidence that low oxygen levels occur.
- [P2] gold not_applicable, tier 2: Q: Can masks cause oxygen restriction in individuals with previous lung and breathing problems?
A: There is some evidence, however, that prolonged use of N-95 masks in patients with preexisting lung disease could cause some build-up of carbon dioxide levels in the body. People with preexisting lung 
- [P3] gold irrelevant, tier 1: Q: What is hypoxia?
A: Hypoxia means “low oxygen.” In aquatic ecosystems, low oxygen usually means a concentration of
less than 2-3 milligrams of oxygen per liter of water (mg/l).
- [P4] gold not_applicable, tier 2: Q: What is hypoxia?
A: Hypoxia refers to cells or tissues not having enough oxygen to function effectively.
- [P5] gold refutes, tier 2, decisive: Q: Does face masks cause hypoxia?
A: Absolutely not. We wear masks all day long in the hospital. The masks are designed to be breathed through and there is no evidence that low oxygen levels occur. There is some evidence, however, that prolonged use of N-95 masks in patients with preexisting lung di

**Cited:** ['P1', 'P5']  **Error:** None

```
SC1 "Wearing face masks causes hypoxia." -> Refuted (0.74; S=0.00 R=0.74): P1 refutes (tier 2); P2 not_applicable (tier 2) [entity: The passage covers N-95 masks in people with preexisting lung disease, not face masks in general. It also discusses carbon dioxide build-up rather than hypoxia.]; P3 irrelevant (tier 1) [entity: The passage defines hypoxia in aquatic ecosystems. It does not discuss face masks or human oxygen levels.]; P4 irrelevant (tier 2) [entity: Passage only defines hypoxia; it does not mention face masks or any cause of hypoxia.]; P5 refutes (tier 2)
```

## av-0836  gold=Conflicting  pred=Refuted (0.88)  edge=quantity_mismatch

**Claim:** Wisconsin is clearly seeing a decline in COVID infections

- [P1] gold refutes, tier 1, decisive: Q: How many confirmed cases in Wisconsin during this time period?
A: Zooming in to the last six days (April 15 to 20), Wisconsin had between 147 and 170 new confirmed cases per day. The tally was lower the days before that due to a lower number of tests being performed.

The most recent tally releas
- [P2] gold not_applicable, tier 1: Q: What about hospitalizations?
A: This is the lone metric that shows a decline over the last couple weeks.

After rising to start the month, the daily tally leveled off around 440 per day from April 9 to 14.

The number then dropped for two days before holding steady between 357 and 361 from April 
- [P3] gold refutes, tier 2, decisive: Q: Does this show a clear decline in COVID infections?
A: There are a lot of ways to slice the coronavirus data, but this is an exaggeration.

New cases and deaths in the week before this claim were roughly in line with both the preceding week and the averages for the month of April. Hospitalization

**Cited:** ['P1', 'P2', 'P3']  **Error:** None

```
SC1 "Wisconsin is seeing a decline in COVID infections" -> Refuted (0.88; S=0.00 R=0.88): P1 refutes (tier 2); P2 refutes (tier 1); P3 refutes (tier 2)
```

## av-0991  gold=Conflicting  pred=NEE (1.00)  edge=condition_mismatch,entity_version_mismatch

**Claim:** Taking Nigella Sativa (Kalonji) seeds with honey can prevent infection from Covid-19.

- [P1] gold not_applicable, tier 1: Q: What anti-covid properties does Nigella Sativa have?
A: COVID-19 pandemic has become a serious public
health concern with high transmission rate affecting
millions of lives worldwide. NS is a potential antiviral
therapy for combating COVID-19 infection. Molecular
docking studies have indicated th
- [P2] gold not_applicable, tier 2: Q: Does there need to be more clinical trial of Nigella Sativa, before conclusions can be drawn?
A: Future clinical trials conducted using TQ will unravel how exactly we can use it in the current COVID-19 pandemic state.
- [P3] gold not_applicable, tier 1: Q: Can Kalonji Seeds In Combination With Honey Cure COVID-19?
A: The seeds have a compound in them that can "constrain" Covid-19, but clinical trials need to be done before this evidence can be proven

**Cited:** []  **Error:** None

```
SC1 "Taking Nigella Sativa (Kalonji) seeds with honey can prevent infection from Covid-19." -> NEE (1.00; S=0.00 R=0.00): P1 not_applicable (tier 1) [entity: Passage discusses Nigella sativa compounds and extracts in docking and preliminary studies, not seeds taken with honey. It also does not address prevention of infection in humans.]; P2 not_applicable (tier 4) [entity: The passage discusses Nigella sativa and its compound thymoquinone in general, not the seeds taken with honey, and it does not address preventing infection specifically.]; P3 not_applicable (tier 1) [metric: The passage addresses curing or constraining Covid-19, not preventing infection, and says clinical trials are still needed.]
```

## av-1256  gold=Conflicting  pred=NEE (0.60)  edge=comparison

**Claim:** The USA has succeeded in reducing greenhouse emissions in previous years.

- [P1] gold supports, tier 1, decisive: Q: When did greenhouse gas emissions drop in the USA?
A: In 2017, total gross U.S. greenhouse gas emissions were 6,472.3 MMT, or million metric tons, carbon dioxide (CO2) Eq.
- [P2] gold supports, tier 1, decisive: Q: What were the total gross U.S. greenhouse gas emissions in 2007?
A: In 2007, total gross U.S. greenhouse gas emissions were 7,371 MMT.
- [P3] gold not_applicable, tier 2: Q: Did the total gross U.S. greenhouse gas emissions rise after 2017?
A: Yes After three years of decline, US carbon dioxide (CO2) emissions rose sharply last year. Based on preliminary power generation, natural gas, and oil consumption data, we estimate emissions increased by 3.4% in 2018.

**Cited:** []  **Error:** None

```
SC1 "The USA reduced its greenhouse gas emissions in previous years." -> NEE (0.60; S=0.40 R=0.00): P1 not_applicable (tier 1); P2 not_applicable (tier 1); P3 supports (tier 2)
```

## av-2548  gold=Conflicting  pred=Refuted (0.60)  edge=condition_mismatch,multi_part,partial_support

**Claim:** Beta-Propiolactone is in vaccines and is known to cause cancer, suspected gastrointestinal, liver, nerve and respiratory, skin and sense organ poison.

- [P1] gold supports, tier 3: Q: Is Beta-Propiolactone in vaccines?
A: Yes What you need to know before you receive Flucelvax Tetra

beta-propiolactone, cetyltrimethylammonium bromide, or polysorbate 80, which are trace
residues from the manufacturing process.
- [P2] gold supports, tier 3: Q: Is Beta-Propiolactone in vaccines?
A: Yes What Rabies Vaccine BP contains

Betapropiolactone and an antibiotic called neomycin may be contained in very small amounts
because they are used in the manufacture of the vaccine.
- [P3] gold supports, tier 1: Q: How does beta-propiolactone get into vaccines?
A: beta-Propiolactone is used for vaccines, tissue grafts, surgical instruments, and enzymes, as a sterilant of
blood plasma, water, milk, and nutrient broth, and as a vapor-phase disinfectant in enclosed spaces.
- [P4] gold refutes, tier 1, decisive: Q: What side effects can Beta-Propiolactone cause?
A: Acute Effects:
Acute inhalation exposure beta-propiolactone causes severe irritation of the eyes, nose, throat, and
respiratory tract in humans.  Acute dermal exposure may cause irritation of the skin, blistering, or burns in
humans.  Contact wit

**Cited:** ['P4']  **Error:** None

```
SC1 "Beta-propiolactone is in vaccines." -> Supported (0.80; S=0.80 R=0.00): P1 supports (tier 3); P2 supports (tier 3); P3 supports (tier 1); P4 irrelevant (tier 1) [other: The passage does not mention vaccines.]
SC2 "Beta-propiolactone is known to cause cancer." -> Refuted (0.60; S=0.00 R=0.60): P1 irrelevant (tier 3) [metric: Passage does not discuss carcinogenicity.]; P2 irrelevant (tier 3) [metric: The passage does not discuss carcinogenicity.]; P3 irrelevant (tier 1) [metric: Passage only discusses uses, not carcinogenicity.]; P4 refutes (tier 1)
SC3 "Beta-propiolactone is a suspected gastrointestinal and liver poison." -> Supported (0.70; S=0.70 R=0.00): P1 irrelevant (tier 3) [metric: Passage does not discuss GI or liver toxicity.]; P2 irrelevant (tier 3) [metric: The passage does not discuss gastrointestinal or liver toxicity.]; P3 irrelevant (tier 1) [metric: No toxicity information.]; P4 supports (tier 1)
SC4 "Beta-propiolactone is a suspected nerve poison." -> Supported (0.55; S=0.55 R=0.00): P1 irrelevant (tier 3) [metric: Passage does not discuss neurotoxicity.]; P2 irrelevant (tier 3) [metric: The passage does not discuss neurotoxicity.]; P3 irrelevant (tier 1) [metric: No toxicity information.]; P4 supports (tier 1)
SC5 "Beta-propiolactone is a suspected respiratory poison." -> Supported (0.75; S=0.75 R=0.00): P1 irrelevant (tier 3) [metric: Passage does not discuss respiratory toxicity.]; P2 irrelevant (tier 3) [metric: The passage does not discuss respiratory toxicity.]; P3 irrelevant (tier 1) [metric: No toxicity information.]; P4 supports (tier 1)
SC6 "Beta-propiolactone is a suspected skin and sense organ poison." -> Supported (0.75; S=0.75 R=0.00): P1 irrelevant (tier 3) [metric: Passage does not discuss skin or sense organ toxicity.]; P2 irrelevant (tier 3) [metric: The passage does not discuss skin or sense organ toxicity.]; P3 irrelevant (tier 1) [metric: No toxicity information.]; P4 supports (tier 1)
```
