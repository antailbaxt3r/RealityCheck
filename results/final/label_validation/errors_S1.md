# Errors: S1

## av-0328  gold=Supported  pred=NEE (0.81)  edge=topical_distractor

**Claim:** Bonnie Henry issued advice about living with the threat of Covid-19.

- [P1] gold not_applicable, tier 1: Q: Is Bonnie Henry qualified to give sound medical advice
A: Yes Dr. Bonnie Henry, MD MPH FRCPC, Deputy Provincial Health Officer for the Province of British Columbia, and Associate Professor, UBC School of Population of Public Health, is a specialist in Public Health and Preventive Medicine and is 
- [P2] gold supports, tier 2, decisive: Q: Has Bonnie Henry made any statements concerning the Covid-19 pandemic
A: Yes An example is when she made a statement about the easing of restrictions imposed due to the pandemic
- [P3] gold irrelevant, tier 2: Q: What percentage of world's Covid-19 cases are from USA?
A: about 25%

**Cited:** []  **Error:** None

```
SC1 "Bonnie Henry issued advice about living with the threat of Covid-19." -> NEE (0.81; S=0.00 R=0.00): P1 not_applicable (tier 2) [metric: The passage describes Henry's credentials and roles. It does not mention any advice she gave about living with the threat of Covid-19.]; P2 not_applicable (tier 2) [time: The passage covers a statement about easing restrictions, apparently from 2022 per the URL, not advice about living with the threat of Covid-19 around July 2020.]; P3 irrelevant (tier 2) [entity: The passage gives the US share of global Covid-19 cases. It does not mention Bonnie Henry or any advice she issued.]
```

## av-0702  gold=Supported  pred=NEE (0.82)  edge=topical_distractor

**Claim:** No single Covid-19 research has been sponsored in Nigeria

- [P1] gold not_applicable, tier 2: Q: Is there significant vaccine research in Nigeria?
A: There is no significant research and development activity in the country.
- [P2] gold not_applicable, tier 2: Q: Is there significant vaccine research in Nigeria?
A: Nigeria relies on imported active pharmaceutical ingredients as well as equipment used in drug manufacturing.
- [P3] gold irrelevant, tier 1: Q: Have there been confirmed cases of COVID-19 in children?
A: Yes There has been confirmed cases of COVID-19 in children.

**Cited:** []  **Error:** None

```
SC1 "No single Covid-19 research study has been sponsored in Nigeria." -> NEE (0.82; S=0.00 R=0.00): P1 not_applicable (tier 2) [metric: The passage covers general vaccine R&D activity in Nigeria and says there is none of significance. It does not address the number of sponsored Covid-19 research studies, and 'no significant' is not the same as 'not a single one'.]; P2 irrelevant (tier 2) [metric: The passage covers Nigeria's dependence on imported drug ingredients and equipment. It says nothing about whether any Covid-19 research has been sponsored.]; P3 irrelevant (tier 1) [entity: The passage is about COVID-19 cases in children, not about sponsored COVID-19 research in Nigeria.]
```

## av-1162  gold=Supported  pred=NEE (0.65)  edge=multi_part,partial_support

**Claim:** HHS has designated the coronavirus test as an essential health benefit. That means, by definition, it's covered in the private health insurance of every American, as well as covered by Medicare and Medicaid.

- [P1] gold supports, tier 1: Q: Does Medicare cover the Corona test?
A: Yes Medicare Part B (Medical Insurance) covers a test to see if you have coronavirus (officially called coronavirus disease 2019 or COVID-19).
- [P2] gold supports, tier 1: Q: Does Medicaid cover the corona test?
A: Yes “Our new code will help encourage doctors and laboratories to use these essential tests for patients who need them. At the same time, we are providing critical information to our 130 million beneficiaries, many of whom are understandably wondering what 
- [P3] gold supports, tier 3: Q: Is a corona test covered in the private health insurance of every American
A: Yes We are taking decisive action to help prevent the spread of this disease, to ensure that people have coverage for and access to needed testing, and to help patients who are infected receive the care and treatment th

**Cited:** []  **Error:** None

```
SC1 "HHS has designated the coronavirus test as an essential health benefit." -> NEE (0.82; S=0.00 R=0.00): P1 irrelevant (tier 1) [metric: Passage does not mention any essential health benefit designation by HHS.]; P2 not_applicable (tier 1) [metric: The passage describes CMS creating a billing code and calls the tests 'essential'. It does not say HHS designated the test an essential health benefit.]; P3 irrelevant (tier 3) [entity: The passage does not mention HHS or any essential health benefit designation.]
SC2 "The coronavirus test is covered by the private health insurance of every American." -> Supported (0.50; S=0.50 R=0.00): P1 irrelevant (tier 1) [entity: Passage covers only Medicare, not private insurance.]; P2 irrelevant (tier 1) [entity: The passage does not mention private health insurance.]; P3 supports (tier 3)
SC3 "The coronavirus test is covered by Medicare." -> NEE (0.65; S=0.00 R=0.00): P1 not_applicable (tier 1) [time: Archived page from 2021, not as of 2020-03-04; it also does not tie coverage to an essential health benefit designation.]; P2 not_applicable (tier 1) [metric: The passage says CMS is giving its 130 million beneficiaries information about coverage. It never explicitly states that Medicare covers the test.]; P3 irrelevant (tier 3) [entity: The passage does not discuss Medicare.]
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

## av-0105  gold=Supported  pred=NEE (0.87)  edge=comparison,low_reliability_only,multi_part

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
SC1 "Sweden never had a COVID-19 lockdown." -> Supported (0.60; S=0.60 R=0.00): P1 irrelevant (tier 4) [metric: The passage gives only a death rate and says nothing about whether Sweden had a lockdown.]; P2 irrelevant (tier 4) [other: The passage does not mention Sweden or any lockdown.]; P3 irrelevant (tier 4) [entity: The passage does not mention Sweden or lockdowns.]; P4 irrelevant (tier 4) [other: The passage says nothing about Sweden's lockdown policy.]; P5 supports (tier 4)
SC2 "Sweden has a lower COVID-19 death rate than Spain." -> NEE (0.87; S=0.00 R=0.00): P1 not_applicable (tier 4) [comparator: The passage gives no figure for Spain, so there is nothing to compare against.]; P2 not_applicable (tier 4) [comparator: The passage gives Spain's death rate only, with no figure for Sweden, so no comparison can be made.]; P3 irrelevant (tier 4) [entity: The passage gives only Italy's death rate, with nothing on Sweden or Spain.]; P4 irrelevant (tier 4) [entity: The passage gives only a UK figure, nothing for Sweden or Spain.]; P5 irrelevant (tier 4) [metric: Passage only lists lockdown countries; no death rates.]
SC3 "Sweden has a lower COVID-19 death rate than Italy." -> NEE (0.88; S=0.00 R=0.00): P1 not_applicable (tier 4) [comparator: The passage gives no figure for Italy, so there is nothing to compare against.]; P2 irrelevant (tier 4) [entity: The passage covers only Spain, not Sweden or Italy.]; P3 not_applicable (tier 4) [entity: The passage gives Italy's rate alone, with no figure for Sweden to compare against, and no date.]; P4 irrelevant (tier 4) [entity: The passage gives only a UK figure, nothing for Sweden or Italy.]; P5 irrelevant (tier 4) [metric: Passage only lists lockdown countries; no death rates.]
SC4 "Sweden has a lower COVID-19 death rate than the United Kingdom." -> NEE (0.88; S=0.00 R=0.00): P1 not_applicable (tier 4) [comparator: The passage gives no figure for the United Kingdom, so there is nothing to compare against.]; P2 irrelevant (tier 4) [entity: The passage covers only Spain, not Sweden or the United Kingdom.]; P3 irrelevant (tier 4) [entity: The passage does not mention Sweden or the UK.]; P4 not_applicable (tier 4) [comparator: The passage gives the UK death rate but no figure for Sweden, so no comparison can be made.]; P5 irrelevant (tier 4) [metric: Passage only lists lockdown countries; no death rates.]
```

## av-3226  gold=Supported  pred=Conflicting (0.60)  edge=multi_part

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

**Cited:** ['P3', 'P5']  **Error:** None

```
SC1 "After testing positive for COVID-19, US President Donald Trump was given a treatment made by the company Regeneron." -> Supported (0.98; S=0.98 R=0.00): P1 supports (tier 2); P2 not_applicable (tier 2); P3 irrelevant (tier 3) [entity: The passage describes how REGN-COV2 was developed. It never mentions Trump receiving the treatment.]; P4 irrelevant (tier 2) [other: The passage describes how the antibodies were tested and does not say that Trump received a Regeneron treatment.]; P5 supports (tier 2)
SC2 "The Regeneron treatment given to Donald Trump for COVID-19 was developed from the use of fetal tissue." -> Conflicting (0.60; S=0.65 R=0.60): P1 irrelevant (tier 2) [metric: Passage does not discuss how the treatment was developed or any use of fetal tissue.]; P2 not_applicable (tier 2) [metric: The passage names the treatment but says nothing about how it was developed or whether fetal tissue was used.]; P3 refutes (tier 3); P4 not_applicable (tier 2) [metric: The passage covers the testing step (a cell line), not whether the treatment was developed from fetal tissue. It does not say where the cell line came from.]; P5 supports (tier 2)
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
SC2 "This is the first three-year consecutive decline in US life expectancy in a hundred years." -> Conflicting (0.45; S=0.80 R=0.45): P1 refutes (tier 1); P2 supports (tier 1); P3 irrelevant (tier 1) [other: The passage says nothing about how this decline compares historically or about a hundred-year span.]
SC3 "The decline in US life expectancy is caused by surges in suicides." -> Supported (0.75; S=0.75 R=0.00): P1 irrelevant (tier 1) [metric: The passage gives only life expectancy values and says nothing about causes such as suicides.]; P2 irrelevant (tier 1) [other: Passage does not discuss the causes of the decline.]; P3 supports (tier 1)
SC4 "The decline in US life expectancy is caused by surges in drug overdoses." -> Supported (0.75; S=0.75 R=0.00): P1 irrelevant (tier 1) [metric: The passage gives only life expectancy values and says nothing about causes such as drug overdoses.]; P2 irrelevant (tier 1) [other: Passage does not discuss drug overdoses.]; P3 supports (tier 1)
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

## av-0494  gold=Refuted  pred=NEE (0.78)  edge=condition_mismatch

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
SC1 "A grocery store worker who wore a mask for hours at a time got a lung infection (pleurisy) from breathing in her own bacteria." -> NEE (0.78; S=0.00 R=0.00): P1 irrelevant (tier 3) [entity: The passage only defines pleurisy as inflammation of the pleura. It does not discuss the grocery store worker, mask wearing, or breathing in one's own bacteria as a cause.]; P2 not_applicable (tier 2) [entity: The passage lists general causes of pleurisy. It does not discuss the grocery store worker, mask wearing, or breathing in one's own bacteria.]; P3 not_applicable (tier 4) [other: The passage gives a generic Q&A about catching a virus from your own bacteria. It does not address the grocery worker, mask wearing, pleurisy, or bacterial lung infection.]
```

## av-0511  gold=Refuted  pred=Conflicting (0.60)  edge=-

**Claim:** Myanmar citizens to get free phone internet.

- [P1] gold not_applicable, tier 2: Q: What kind of satellite is being built by Myanmar
A: An earth observation satellite
- [P2] gold not_applicable, tier 2: Q: Is the satellite supposed to also deliver free internet access to the people of Myanmar
A: No It will be used to raise productivity in agriculture, as well as to prevent and reduce damage from disasters and monitor environmental pollution
- [P3] gold not_applicable, tier 4: Q: What was the reason the claim says Myanmar citizens are to get free phone internet?
A: Myanmar citizens to get free phone internet when  its own satellite using Japan’s technology is launched.
- [P4] gold not_applicable, tier 4: Q: Was Myanmar launching a satellite at the time of the claim (2020)
A: Yes Myanmar Aerospace Engineering University, was launching what it called a 'micro satellite'
- [P5] gold not_applicable, tier 4: Q: Was the satellite going to provide free mobile internet to myanmar citizens?
A: No it will only give images, its not a communication satellite.

**Cited:** ['P2', 'P3', 'P5']  **Error:** None

```
SC1 "Myanmar citizens will get free phone internet." -> Conflicting (0.60; S=0.60 R=0.90): P1 irrelevant (tier 2) [metric: The passage is about Myanmar's earth observation satellite, not about the cost of mobile internet for citizens.]; P2 refutes (tier 2); P3 supports (tier 4); P4 irrelevant (tier 4) [metric: The passage concerns a micro-satellite launch by a university. It says nothing about the cost of phone internet for citizens.]; P5 refutes (tier 4)
```

## av-2256  gold=Conflicting  pred=NEE (0.76)  edge=multi_part,partial_support,topical_distractor

**Claim:** People catching and spreading chickenpox have been vaccinated.

- [P1] gold supports, tier 1: Q: Can you catch chicken pox after vaccination?
A: Yes A case-control study conducted from 1997 to 2003 showed that 1 dose of vaccine was 97% effective in the first year after vaccination and 86% effective in the second year. From the second to eighth year after vaccination, the vaccine effectivenes
- [P2] gold not_applicable, tier 1: Q: After the vaccine for chickenpox rolled out did cases drop?
A: Yes From 1995 to 2001, chickenpox hospitalizations declined by 72 percent and deaths, among those 50 years old and younger, decreased by 75% or more.
- [P3] gold irrelevant, tier 4: Q: Have there been reports of people going to ERs with fungal lung infections from wearing masks?
A: No There are no news reports on people going to ERs with fungal lung infections from wearing masks.

**Cited:** []  **Error:** None

```
SC1 "People who catch chickenpox have been vaccinated." -> NEE (0.76; S=0.00 R=0.00): P1 not_applicable (tier 1); P2 not_applicable (tier 1) [metric: The passage reports population-level declines in hospitalizations and deaths. It does not give the vaccination status of the people who catch chickenpox.]; P3 irrelevant (tier 4) [entity: The passage is about fungal lung infections from wearing masks, not chickenpox or vaccination.]
SC2 "People who spread chickenpox have been vaccinated." -> NEE (0.82; S=0.00 R=0.00): P1 irrelevant (tier 1) [metric: Passage does not discuss transmission or spreading of chickenpox by vaccinated people.]; P2 not_applicable (tier 1) [metric: The passage says nothing about the vaccination status of people who spread chickenpox. It only reports population-level outcome declines.]; P3 irrelevant (tier 4) [entity: The passage is about fungal lung infections from wearing masks, not chickenpox spread or vaccination.]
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

## av-3522  gold=Conflicting  pred=Refuted (0.93)  edge=condition_mismatch,topical_distractor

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
SC1 "Wearing face masks causes hypoxia." -> Refuted (0.93; S=0.00 R=0.93): P1 refutes (tier 2); P2 not_applicable (tier 2) [entity: The passage covers N-95 masks in people with preexisting lung disease, not face masks in general. It also discusses carbon dioxide build-up rather than hypoxia.]; P3 irrelevant (tier 1) [entity: The passage defines hypoxia in aquatic ecosystems. It does not discuss face masks or human oxygen levels.]; P4 irrelevant (tier 2) [entity: Passage only defines hypoxia; it does not mention face masks or any cause of hypoxia.]; P5 refutes (tier 2)
```

## av-0836  gold=Conflicting  pred=Refuted (0.97)  edge=quantity_mismatch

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
SC1 "Wisconsin is seeing a decline in COVID infections" -> Refuted (0.97; S=0.00 R=0.97): P1 refutes (tier 2); P2 refutes (tier 1); P3 refutes (tier 2)
```

## av-0991  gold=Conflicting  pred=NEE (0.67)  edge=condition_mismatch,entity_version_mismatch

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
SC1 "Taking Nigella Sativa (Kalonji) seeds with honey can prevent infection from Covid-19." -> NEE (0.67; S=0.00 R=0.00): P1 not_applicable (tier 1) [entity: Passage discusses Nigella sativa compounds and extracts in docking and preliminary studies, not seeds taken with honey. It also does not address prevention of infection in humans.]; P2 not_applicable (tier 4) [entity: The passage discusses Nigella sativa and its compound thymoquinone in general, not the seeds taken with honey, and it does not address preventing infection specifically.]; P3 not_applicable (tier 1) [metric: The passage addresses curing or constraining Covid-19, not preventing infection, and says clinical trials are still needed.]
```

## av-1256  gold=Conflicting  pred=Supported (0.50)  edge=comparison

**Claim:** The USA has succeeded in reducing greenhouse emissions in previous years.

- [P1] gold supports, tier 1, decisive: Q: When did greenhouse gas emissions drop in the USA?
A: In 2017, total gross U.S. greenhouse gas emissions were 6,472.3 MMT, or million metric tons, carbon dioxide (CO2) Eq.
- [P2] gold supports, tier 1, decisive: Q: What were the total gross U.S. greenhouse gas emissions in 2007?
A: In 2007, total gross U.S. greenhouse gas emissions were 7,371 MMT.
- [P3] gold not_applicable, tier 2: Q: Did the total gross U.S. greenhouse gas emissions rise after 2017?
A: Yes After three years of decline, US carbon dioxide (CO2) emissions rose sharply last year. Based on preliminary power generation, natural gas, and oil consumption data, we estimate emissions increased by 3.4% in 2018.

**Cited:** ['P3']  **Error:** None

```
SC1 "The USA reduced its greenhouse gas emissions in previous years." -> Supported (0.50; S=0.50 R=0.00): P1 not_applicable (tier 1); P2 not_applicable (tier 1); P3 supports (tier 2)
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
SC1 "Beta-propiolactone is in vaccines." -> Supported (0.95; S=0.95 R=0.00): P1 supports (tier 3); P2 supports (tier 3); P3 supports (tier 1); P4 irrelevant (tier 1) [other: The passage does not mention vaccines.]
SC2 "Beta-propiolactone is known to cause cancer." -> Refuted (0.60; S=0.00 R=0.60): P1 irrelevant (tier 3) [metric: Passage does not discuss carcinogenicity.]; P2 irrelevant (tier 3) [metric: The passage does not discuss carcinogenicity.]; P3 irrelevant (tier 1) [metric: Passage only discusses uses, not carcinogenicity.]; P4 refutes (tier 1)
SC3 "Beta-propiolactone is a suspected gastrointestinal and liver poison." -> Supported (0.70; S=0.70 R=0.00): P1 irrelevant (tier 3) [metric: Passage does not discuss GI or liver toxicity.]; P2 irrelevant (tier 3) [metric: The passage does not discuss gastrointestinal or liver toxicity.]; P3 irrelevant (tier 1) [metric: No toxicity information.]; P4 supports (tier 1)
SC4 "Beta-propiolactone is a suspected nerve poison." -> Supported (0.55; S=0.55 R=0.00): P1 irrelevant (tier 3) [metric: Passage does not discuss neurotoxicity.]; P2 irrelevant (tier 3) [metric: The passage does not discuss neurotoxicity.]; P3 irrelevant (tier 1) [metric: No toxicity information.]; P4 supports (tier 1)
SC5 "Beta-propiolactone is a suspected respiratory poison." -> Supported (0.75; S=0.75 R=0.00): P1 irrelevant (tier 3) [metric: Passage does not discuss respiratory toxicity.]; P2 irrelevant (tier 3) [metric: The passage does not discuss respiratory toxicity.]; P3 irrelevant (tier 1) [metric: No toxicity information.]; P4 supports (tier 1)
SC6 "Beta-propiolactone is a suspected skin and sense organ poison." -> Supported (0.75; S=0.75 R=0.00): P1 irrelevant (tier 3) [metric: Passage does not discuss skin or sense organ toxicity.]; P2 irrelevant (tier 3) [metric: The passage does not discuss skin or sense organ toxicity.]; P3 irrelevant (tier 1) [metric: No toxicity information.]; P4 supports (tier 1)
```

## av-0566  gold=NEE  pred=Supported (0.50)  edge=topical_distractor

**Claim:** Vitamin B17 deficiency causes cancer.

- [P1] gold not_applicable, tier 2: Q: What can a Vitamin B17 deficiency cause on the body?
A: A common theory suggests that cancer is caused by a deficiency in vitamin B17
- [P2] gold not_applicable, tier 4: Q: What do proponents of vitamin B17 suggest it can help with?
A: Vitamin B17 (Amygdalin, Nitrilosides, or laetrile) – A substance found in a number of seeds, sprouts, beans, tubers and grains. While toxic in large quantities, proponents claim that it is effective in cancer treatment and prevention
- [P3] gold irrelevant, tier 1: Q: Is there evidence to suggest that vitamin D could prevent or treat COVID-19?
A: We found no clinical evidence on vitamin D in COVID-19. There was no evidence related to vitamin D deficiency predisposing to COVID-19, nor were there studies of supplementation for preventing or treating COVID-19.

**Cited:** ['P1']  **Error:** None

```
SC1 "Vitamin B17 deficiency causes cancer." -> Supported (0.50; S=0.50 R=0.00): P1 supports (tier 2); P2 not_applicable (tier 4) [metric: The passage only reports proponents' claims that B17 treats or prevents cancer. It says nothing about B17 deficiency causing cancer.]; P3 irrelevant (tier 1) [entity: Passage is about vitamin D and COVID-19, not vitamin B17 deficiency and cancer.]
```
