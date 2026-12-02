# Errors: S2

## av-0328  gold=Supported  pred=NEE (0.88)  edge=topical_distractor

**Claim:** Bonnie Henry issued advice about living with the threat of Covid-19.

- [P1] gold irrelevant, tier 1: Q: Has Japan issued a health advisory listing drinking water as a prevention method for COVID-19?
A: No The Japanese Ministry of Health, Labor, and Welfare has not listed drinking water as a prevention method for COVID-19.
- [P2] gold irrelevant, tier 2: Q: What percentage of world's Covid-19 cases are from USA?
A: about 25%
- [P3] gold supports, tier 2, decisive: Q: Has Bonnie Henry made any statements concerning the Covid-19 pandemic
A: Yes An example is when she made a statement about the easing of restrictions imposed due to the pandemic
- [P4] gold not_applicable, tier 1: Q: Is Bonnie Henry qualified to give sound medical advice
A: Yes Dr. Bonnie Henry, MD MPH FRCPC, Deputy Provincial Health Officer for the Province of British Columbia, and Associate Professor, UBC School of Population of Public Health, is a specialist in Public Health and Preventive Medicine and is 
- [P5] gold irrelevant, tier 2: Q: What is Regenron's Covid-19  dual antibody?
A: REGN-COV2
- [P6] gold irrelevant, tier 1: Q: What Is COVID-19?
A: COVID-19 is a new strain of coronavirus

**Cited:** []  **Error:** None

```
SC1 "Bonnie Henry issued advice about living with the threat of Covid-19." -> NEE (0.88; S=0.00 R=0.00): P1 irrelevant (tier 1) [entity: The passage concerns Japan's health ministry and drinking water, not Bonnie Henry or her advice on living with COVID-19.]; P2 irrelevant (tier 2) [entity: The passage gives the US share of global Covid-19 cases. It does not mention Bonnie Henry or any advice she issued.]; P3 not_applicable (tier 2) [time: The passage covers a statement about easing restrictions, apparently from 2022 per the URL, not advice about living with the threat of Covid-19 around July 2020.]; P4 not_applicable (tier 2) [metric: The passage describes Henry's credentials and roles. It does not mention any advice she gave about living with the threat of Covid-19.]; P5 irrelevant (tier 2) [entity: The passage is about Regeneron's antibody treatment, not about Bonnie Henry or any advice she gave.]; P6 irrelevant (tier 1) [entity: The passage only defines COVID-19. It does not mention Bonnie Henry or any advice she issued.]
```

## av-0336  gold=Supported  pred=Conflicting (0.55)  edge=multi_part,topical_distractor

**Claim:** South Africa has expertise in the development and trial of a range of vaccines.

- [P1] gold irrelevant, tier 2: Q: Is there significant vaccine research in Nigeria?
A: There is no significant research and development activity in the country.
- [P2] gold irrelevant, tier 1: Q: Have there been confirmed cases of COVID-19 in children?
A: Yes There has been confirmed cases of COVID-19 in children.
- [P3] gold supports, tier 1, decisive: Q: What other experience does South Africa have in vaccine development?
A: They have developed a technology package for the manufacture of Haemophilus influenzae type b (Hib) conjugate vaccine, and the institute is currently developing a vaccine against group b strep, or GBS. This bacterium is usual
- [P4] gold supports, tier 1, decisive: Q: Is South African president Ramaphosa correct about country’s ability to make vaccines?
A: South Africa has a history of producing human vaccines, though since the early 2000s it has not manufactured vaccines start to finish, largely due to cost.
The country has the expertise to develop vaccines, 
- [P5] gold supports, tier 1, decisive: Q: Has South Africa developed vaccines?
A: But there is only one locally developed human vaccine, The vaccine, developed by a team mostly from UCT, aimed to protect people against a strain of HIV. .
- [P6] gold irrelevant, tier 2: ... the Pixel 9 Pro has a 4700mAh battery and the Pixel 9 Pro XL has a 5060mAh battery. ... That gives us a battery in the Pixel 9 Pro XL that matches the Pixel 8 Pro

**Cited:** ['P3', 'P4', 'P5']  **Error:** None

```
SC1 "South Africa has expertise in the development of a range of vaccines." -> Conflicting (0.55; S=0.92 R=0.55): P1 irrelevant (tier 2) [entity: The passage is about Nigeria, not South Africa.]; P2 irrelevant (tier 1) [entity: The passage is about COVID-19 cases in children, not South Africa's vaccine development expertise.]; P3 supports (tier 1); P4 supports (tier 1); P5 refutes (tier 1); P6 irrelevant (tier 2) [entity: Passage is about Pixel 9 Pro battery capacities, not South Africa's vaccine development.]
SC2 "South Africa has expertise in the trial of a range of vaccines." -> Supported (0.75; S=0.75 R=0.00): P1 irrelevant (tier 2) [entity: The passage is about Nigeria and does not mention South African vaccine trials.]; P2 irrelevant (tier 1) [entity: The passage is about COVID-19 cases in children, not South Africa's vaccine trial expertise.]; P3 not_applicable (tier 1) [metric: The passage counts clinical trials in general and does not say they are vaccine trials or speak to expertise in vaccine trials specifically.]; P4 supports (tier 1); P5 irrelevant (tier 1) [metric: The passage discusses vaccine development, not expertise in vaccine trials.]; P6 irrelevant (tier 2) [entity: Passage is about Pixel 9 Pro battery capacities, not South Africa's vaccine trials.]
```

## av-3226  gold=Supported  pred=NEE (0.48)  edge=multi_part,topical_distractor

**Claim:** US President Donald Trump following his positive diagnosis of COVID-19, was given treatment developed from the use of fetal tissue, made by the company Regeneron.

- [P1] gold not_applicable, tier 3: Q: How was REGN-COV2 developed?
A: To develop REGN-COV2, Regeneron scientists evaluated thousands of fully-human antibodies produced by the company's VelocImmune® mice, which have been genetically modified to have a human immune system, as well as antibodies identified from humans who have recovered
- [P2] gold supports, tier 2, decisive: Q: What cell lines were used?
A: The effectiveness of the antibody therapy was tested by employing a fetal tissue cell line from the 1980s widely used in biomedical research, according to Regeneron Pharmaceuticals, its manufacturer. The cell line is old enough that it would fall outside restrictions
- [P3] gold irrelevant, tier 1: Q: What Is COVID-19?
A: COVID-19 is a new strain of coronavirus
- [P4] gold irrelevant, tier 1: Q: Is gargling warm water with salt or vinegar listed as an effective treatment for COVID-19 by the World Health Organization (WHO)?
A: No No, gargling warm water with salt or vinegar is not listed as an effective treatment for COVID-19 by the World Health Organization (WHO).
- [P5] gold supports, tier 2, decisive: Q: Was Trump given a Covid-19 treatment made by Regeneron?
A: Yes The President's physician, Sean Conley, said in a statement that Mr Trump "remains fatigued but in good spirits" after receiving an intravenous dose of Regeneron Pharmaceuticals' dual antibody.
- [P6] gold not_applicable, tier 2: Q: What were the antibodies tested with?
A: These antibodies were then tested against a replica of COVID-19 that was present in what is called a “cell line,” meant to simulate the virus' effect on the human body.
- [P7] gold irrelevant, tier 2: Q: Is quinine used as anti-viral drug against Covid-19?
A: Quinine is used chiefly in the treatment of malaria.
- [P8] gold not_applicable, tier 2: Q: What is Regenron's Covid-19  dual antibody?
A: REGN-COV2

**Cited:** []  **Error:** None

```
SC1 "After testing positive for COVID-19, US President Donald Trump was given a treatment made by the company Regeneron." -> Supported (0.89; S=0.89 R=0.00): P1 irrelevant (tier 3) [entity: The passage describes how REGN-COV2 was developed. It never mentions Trump receiving the treatment.]; P2 supports (tier 2); P3 irrelevant (tier 1) [other: Passage only defines COVID-19; it does not mention Trump or Regeneron.]; P4 irrelevant (tier 1) [entity: Passage is about gargling salt water, not Trump's Regeneron treatment.]; P5 supports (tier 2); P6 irrelevant (tier 2) [other: The passage describes how the antibodies were tested and does not say that Trump received a Regeneron treatment.]; P7 irrelevant (tier 2) [entity: Passage is about quinine's use for malaria, not Trump or Regeneron treatment.]; P8 not_applicable (tier 2)
SC2 "The Regeneron treatment given to Donald Trump for COVID-19 was developed from the use of fetal tissue." -> NEE (0.48; S=0.52 R=0.24): P1 refutes (tier 3); P2 supports (tier 2); P3 irrelevant (tier 1) [other: Passage does not discuss the Regeneron treatment or fetal tissue.]; P4 irrelevant (tier 1) [entity: Passage does not discuss Regeneron or fetal tissue.]; P5 irrelevant (tier 2) [metric: Passage does not discuss how the treatment was developed or any use of fetal tissue.]; P6 not_applicable (tier 2) [metric: The passage covers the testing step (a cell line), not whether the treatment was developed from fetal tissue. It does not say where the cell line came from.]; P7 irrelevant (tier 2) [entity: Passage does not discuss Regeneron treatment or fetal tissue.]; P8 not_applicable (tier 2) [metric: The passage names the treatment but says nothing about how it was developed or whether fetal tissue was used.]
```

## av-2439  gold=Refuted  pred=Conflicting (0.60)  edge=multi_part,partial_support,topical_distractor

**Claim:** America’s life expectancy has declined for the last three years in a row, the first time in a hundred years, because of surges in suicides and drug overdoses.

- [P1] gold supports, tier 1: Q: Is that the first time in a 100 years?
A: That was the first time such a three-year stretch had occurred since the flu pandemic a century ago, the CDC said. So, he’s right about it being "100 years" since something similar happened.
- [P2] gold irrelevant, tier 1: Q: How many confirmed cases in Wisconsin during this time period?
A: Zooming in to the last six days (April 15 to 20), Wisconsin had between 147 and 170 new confirmed cases per day. The tally was lower the days before that due to a lower number of tests being performed.

The most recent tally releas
- [P3] gold irrelevant, tier 2: Q: Did the total gross U.S. greenhouse gas emissions rise after 2017?
A: Yes After three years of decline, US carbon dioxide (CO2) emissions rose sharply last year. Based on preliminary power generation, natural gas, and oil consumption data, we estimate emissions increased by 3.4% in 2018.
- [P4] gold refutes, tier 1, decisive: Q: What was the life expectancy in 2014, 2015, 2016 and 2017?
A: 2014: 78.9 years

2015: 78.7 years

2016: 78.7 years

2017: 78.6 years
- [P5] gold supports, tier 1: Q: What causes of death have caused the decline in life expectancy?
A: A CDC report cited three causes of death that have contributed to the decline in life expectancy: drug overdoses and suicides, as Yang said, but also chronic liver disease. (The CDC said chronic liver disease may be caused by bot
- [P6] gold irrelevant, tier 2: Apple’s numbers aside, it's the real-life figures that we’re interested in, and Mrwhosetheboss put the latest models to the test. ... It’s the iPhone 15 Plus, which came out on top with 13 hours and 19 minutes, a whole 1 hour and 40 more... The iPhone 15 Pro Max clocked in at 11 hours 41, more than 

**Cited:** ['P1', 'P4']  **Error:** None

```
SC1 "US life expectancy has declined for three years in a row." -> Conflicting (0.60; S=0.60 R=0.60): P1 supports (tier 1); P2 irrelevant (tier 1) [entity: The passage covers Wisconsin COVID-19 case counts in April 2020, not US life expectancy.]; P3 irrelevant (tier 2) [entity: The passage is about US carbon dioxide emissions, not life expectancy.]; P4 refutes (tier 1); P5 not_applicable (tier 1); P6 irrelevant (tier 2) [entity: The passage covers iPhone battery tests, not US life expectancy.]
SC2 "This is the first three-year consecutive decline in US life expectancy in a hundred years." -> Supported (0.35; S=0.80 R=0.45): P1 supports (tier 1); P2 irrelevant (tier 1) [entity: The passage covers Wisconsin COVID-19 cases, unrelated to historical trends in life expectancy.]; P3 irrelevant (tier 2) [entity: The passage is about emissions and does not discuss life expectancy history.]; P4 refutes (tier 1); P5 irrelevant (tier 1) [other: The passage says nothing about how this decline compares historically or about a hundred-year span.]; P6 irrelevant (tier 2) [entity: The passage covers iPhone battery tests, not US life expectancy.]
SC3 "The decline in US life expectancy is caused by surges in suicides." -> Supported (0.75; S=0.75 R=0.00): P1 irrelevant (tier 1) [other: Passage does not discuss the causes of the decline.]; P2 irrelevant (tier 1) [entity: The passage does not mention suicides or life expectancy.]; P3 irrelevant (tier 2) [entity: The passage does not mention suicides or life expectancy.]; P4 irrelevant (tier 1) [metric: The passage gives only life expectancy values and says nothing about causes such as suicides.]; P5 supports (tier 1); P6 irrelevant (tier 2) [entity: The passage covers iPhone battery tests, not suicides or life expectancy.]
SC4 "The decline in US life expectancy is caused by surges in drug overdoses." -> Supported (0.75; S=0.75 R=0.00): P1 irrelevant (tier 1) [other: Passage does not discuss drug overdoses.]; P2 irrelevant (tier 1) [entity: The passage does not mention drug overdoses or life expectancy.]; P3 irrelevant (tier 2) [entity: The passage does not mention drug overdoses or life expectancy.]; P4 irrelevant (tier 1) [metric: The passage gives only life expectancy values and says nothing about causes such as drug overdoses.]; P5 supports (tier 1); P6 irrelevant (tier 2) [entity: The passage covers iPhone battery tests, not drug overdoses or life expectancy.]
```

## av-0733  gold=Refuted  pred=Supported (0.85)  edge=quantity_mismatch,topical_distractor

**Claim:** New Coronavirus antibody tests by Swiss pharmaceutical company Roche are 100% accurate.

- [P1] gold irrelevant, tier 2: Q: What is Regenron's Covid-19  dual antibody?
A: REGN-COV2
- [P2] gold refutes, tier 1, decisive: Q: Were the results 100% accurate?
A: No. In conclusion, the Elecsys Anti-SARS-CoV-2 assay gave a specificity of 100% (95%CI
99.1-100) in this evaluation; the manufacturer reported a specificity of 99.81% (95%CI
99.65-99.91).
In this evaluation, the overall sensitivity of the Elecsys Anti-SARS-CoV-2
- [P3] gold irrelevant, tier 2: Q: Does this show a clear decline in COVID infections?
A: There are a lot of ways to slice the coronavirus data, but this is an exaggeration.

New cases and deaths in the week before this claim were roughly in line with both the preceding week and the averages for the month of April. Hospitalization
- [P4] gold not_applicable, tier 1: Q: What is the Roche test?
A: Elecsys Anti-SARS-CoV-2 serology assay is intended for the detection of IgM and IgG
antibodies to SARS-CoV-2 in human serum and plasma.
- [P5] gold irrelevant, tier 1: Q: What Is COVID-19?
A: COVID-19 is a new strain of coronavirus
- [P6] gold irrelevant, tier 1: Q: Do Kalonji seeds contain 100% Hydroxychloroquine?
A: No Hydroxychloroquine is not listed as part of the seeds components.

**Cited:** ['P2']  **Error:** None

```
SC1 "Roche's new coronavirus antibody tests are 100% accurate." -> Supported (0.85; S=0.85 R=0.00): P1 irrelevant (tier 2) [entity: The passage concerns Regeneron's antibody treatment, not Roche's antibody tests, and says nothing about test accuracy.]; P2 supports (tier 1, numbers match); P3 irrelevant (tier 2) [entity: The passage discusses Wisconsin COVID case trends and makes no mention of Roche or antibody test accuracy.]; P4 not_applicable (tier 1) [metric: The passage only describes what the test is meant to detect. It reports no accuracy, sensitivity or specificity figures.]; P5 irrelevant (tier 1) [entity: The passage only defines COVID-19. It does not mention Roche or antibody test accuracy.]; P6 irrelevant (tier 1) [entity: The passage is about the hydroxychloroquine content of Kalonji seeds, not the accuracy of Roche antibody tests.]
```

## av-0768  gold=Refuted  pred=NEE (0.52)  edge=comparison,multi_part,partial_support,quantity_mismatch,topical_distractor

**Claim:** The risk of death from COVID-19 is vastly less than the risk of death from driving your car home in the United States. There are about 36,000 automotive deaths per year, as compared to 36 so far this year [13 March 2020] for COVID-19.

- [P1] gold irrelevant, tier 4: Q: What was the death rate in Spain as a result of COVID-19?
A: 61.17 deaths per 100,000 inhabitants.
- [P2] gold supports, tier 2: Q: How many automotive deaths are predicted in the United States for 2020?
A: 36,600

The National Safety Council (NSC) estimate of total motor-vehicle deaths in the first six months of 2020 is 18,300.
[Full year estimate = 18,300 x 2 = 36,600]
- [P3] gold irrelevant, tier 4: Q: What was the death rate in Sweden as a result of COVID-19?
A: 56.66 deaths per 100,000 inhabitants.
- [P4] gold not_applicable, tier 2: Q: In March 2020 how many people were health experts predicting would die as a result of COVID-19 in the United States?
A: As many as 200,000 to 1.7 million people could die.
- [P5] gold not_applicable, tier 2: Q: In March 2020 how many people were health experts predicting would die as a result of COVID-19 in the United States?
A: Best case scenario (0.1% fatality ratio): 327 people
Worst case scenario (1% fatality ratio): 1.635 million people
- [P6] gold not_applicable, tier 2: Q: Does the U.S Congress predict how much of the U.S population will get Covid?
A: one-third of the U.S,
- [P7] gold irrelevant, tier 4: Q: How many deaths has there been from Covid-19 in United States?
A: 572,200
- [P8] gold refutes, tier 2, decisive: Q: How many people have died as a result of COVID-19 in the United States as of 13 March 2020?
A: 43

**Cited:** []  **Error:** None

```
SC1 "In the United States, the risk of death from COVID-19 is vastly less than the risk of death from driving one's car home." -> NEE (0.52; S=0.00 R=0.48): P1 irrelevant (tier 4) [entity: The passage gives a COVID-19 death rate for Spain, not the United States, and makes no comparison with driving.]; P2 irrelevant (tier 1) [entity: The passage gives only motor-vehicle death counts. It says nothing about COVID-19 death risk, so no comparison can be drawn.]; P3 irrelevant (tier 4) [condition: Passage reports a Swedish COVID-19 death rate. It makes no comparison with driving and does not cover the United States.]; P4 refutes (tier 2); P5 not_applicable (tier 2) [metric: The passage gives projected death scenarios, not a comparison of actual death risk with driving.]; P6 not_applicable (tier 2) [metric: Passage gives a projection of infections, not a comparison of death risk against driving.]; P7 not_applicable (tier 4) [time: Cumulative death total from an unspecified later date, not risk as of 13 March 2020; no comparison to driving.]; P8 not_applicable (tier 2) [comparator: The passage gives only a COVID-19 death count. It makes no comparison with the risk of death from driving.]
SC2 "There are about 36,000 automotive deaths per year in the United States." -> Supported (0.85; S=0.85 R=0.00): P1 irrelevant (tier 4) [entity: The passage does not mention automotive deaths.]; P2 supports (tier 1, numbers match); P3 irrelevant (tier 4) [entity: Passage does not mention automotive deaths.]; P4 irrelevant (tier 2) [entity: Passage does not discuss automotive deaths.]; P5 irrelevant (tier 2) [entity: The passage does not mention automotive deaths.]; P6 irrelevant (tier 2) [entity: Passage does not mention automotive deaths.]; P7 irrelevant (tier 4) [entity: Passage does not discuss automotive deaths.]; P8 irrelevant (tier 2) [entity: The passage does not mention automotive deaths.]
SC3 "As of 13 March 2020 there had been 36 COVID-19 deaths so far that year in the United States." -> NEE (0.52; S=0.00 R=0.48): P1 irrelevant (tier 4) [entity: The passage covers Spain rather than the United States and gives no death count as of 13 March 2020.]; P2 irrelevant (tier 1) [entity: The passage does not mention COVID-19 deaths.]; P3 irrelevant (tier 4) [condition: Passage covers Sweden, not the United States, and gives a per-capita rate rather than a death count as of 13 March 2020.]; P4 not_applicable (tier 2) [metric: Passage gives projected future deaths, not the actual deaths to date.]; P5 not_applicable (tier 2) [metric: The passage gives projected deaths, not the actual year-to-date death count as of 13 March.]; P6 not_applicable (tier 2) [metric: Passage discusses projected cases, not the death count as of 13 March 2020.]; P7 not_applicable (tier 4, numbers contradicts) [time: Cumulative total at an unknown, clearly later date, not as of 13 March 2020.]; P8 refutes (tier 2, numbers contradicts)
```

## av-0729  gold=NEE  pred=Refuted (0.84)  edge=condition_mismatch,multi_part,topical_distractor

**Claim:** Chinese are not taking any medicine or vaccine of coronavirus and are treating themselves at their homes with heat. They take hot steam, do hot gargles, and have hot tea four times a day each. This kills the virus in 4 days and they are free of coronavirus on 5th day.

- [P1] gold not_applicable, tier 2: Q: Has steam or drinking hot water been known to cure the coronavirus
A: “It is very simply not true that you can prevent viral infection by drinking water, if for no other reason than the main method of transmission for coronavirus appears to be droplets landing on surfaces, not virus stuck in your
- [P2] gold irrelevant, tier 1: Q: Can traditional Chinese medicine cure Covid-19?
A: Scientists around the world are working to find and develop treatments for COVID-19. Home remedies and traditional medicine do not cure Covid-19.
- [P3] gold not_applicable, tier 1: Q: What is the WHO recommendation for other forms of medication for COVID-19
A: WHO does not recommend self-medication with any medicines, including antibiotics, as a prevention or cure for COVID-19
- [P4] gold irrelevant, tier 4: Q: Have any medical personnel commented on the claim?
A: The Chief Quality Officer and Chief of Infectious Diseases from the University of Maryland, Dr Faheem Younus tweeted

Most young patients with Coronavirus will be able to hold their breaths for much longer than 10 seconds. And many elderly wit
- [P5] gold irrelevant, tier 1: Q: Can traditional Chinese medicine cure Covid-19?
A: No Scientists around the world are working to find and develop treatments for COVID-19. Home remedies do not cure Covid-19.
- [P6] gold irrelevant, tier 1: Q: Can you hold your breath for 10 seconds if you have Covid-19?
A: It is possible to have no symptoms but still be positive for Covid-19. Therefore if a person could hold their breath for ten seconds before contracting covid 19, it is possible that they would still be able to do so even with Covid 

**Cited:** ['P1', 'P2', 'P5']  **Error:** None

```
SC1 "Chinese people are not taking any medicine or vaccine for coronavirus and are treating themselves at home with heat." -> NEE (0.85; S=0.00 R=0.00): P1 irrelevant (tier 2) [entity: The passage does not discuss what Chinese people are doing to treat coronavirus.]; P2 irrelevant (tier 1) [other: Passage does not describe what Chinese people are actually doing for treatment.]; P3 irrelevant (tier 1) [other: The passage says nothing about what Chinese people are doing to treat coronavirus.]; P4 irrelevant (tier 4) [other: The passage is about a breath-holding self-test, not about Chinese people's medicine use or home heat treatment.]; P5 not_applicable (tier 1) [metric: The passage addresses whether remedies cure COVID-19, not whether Chinese people are forgoing medicine and treating themselves at home with heat.]; P6 irrelevant (tier 1) [other: The passage is about the breath-holding test, not Chinese treatment practices.]
SC2 "Chinese people treat coronavirus at home by taking hot steam, hot gargles and hot tea four times a day each." -> NEE (0.85; S=0.00 R=0.00): P1 irrelevant (tier 2) [entity: The passage does not describe any Chinese home treatment regimen.]; P2 irrelevant (tier 1) [other: Passage does not describe Chinese home treatment practices.]; P3 irrelevant (tier 1) [other: The passage does not describe any Chinese home treatment regimen.]; P4 irrelevant (tier 4) [other: The passage does not discuss the steam, gargle or tea regimen.]; P5 not_applicable (tier 1) [metric: The passage does not describe what home treatment regimen Chinese people use.]; P6 irrelevant (tier 1) [other: The passage does not discuss a heat treatment regimen.]
SC3 "Taking hot steam, hot gargles and hot tea four times a day each kills the coronavirus in 4 days." -> Refuted (0.84; S=0.00 R=0.84): P1 refutes (tier 2); P2 refutes (tier 1); P3 not_applicable (tier 1) [entity: The passage addresses self-medication with medicines in general, not heat remedies such as steam, gargles or tea, and gives no evidence on whether they kill the virus.]; P4 irrelevant (tier 4) [other: The passage does not address whether heat kills the virus.]; P5 refutes (tier 1); P6 irrelevant (tier 1) [other: The passage does not discuss heat killing the virus.]
SC4 "People following the heat regimen of hot steam, hot gargles and hot tea four times a day each are free of coronavirus on the 5th day." -> Refuted (0.83; S=0.00 R=0.83): P1 refutes (tier 2); P2 refutes (tier 1); P3 not_applicable (tier 1) [entity: The passage covers self-medication in general, not the heat regimen, and says nothing about recovery by day 5.]; P4 irrelevant (tier 4) [other: The passage does not address recovery after a heat regimen.]; P5 refutes (tier 1); P6 irrelevant (tier 1) [other: The passage does not discuss recovery timelines.]
```

## av-0511  gold=NEE  pred=Refuted (0.44)  edge=topical_distractor

**Claim:** Myanmar citizens to get free phone internet.

- [P1] gold irrelevant, tier 2: The comparison involved talking on the phone, texting via chat apps, scrolling social media, playing games ... The iPhone lasted for 28 hours and 14 minutes, compared to 27 hours and 18 minutes for the Galaxy phone. ... the iPhone 16 Pro Max beat the Galaxy S24 Ultra by almost an hour.
- [P2] gold not_applicable, tier 4: Q: Was the satellite going to provide free mobile internet to myanmar citizens?
A: No it will only give images, its not a communication satellite.
- [P3] gold not_applicable, tier 2: Q: What kind of satellite is being built by Myanmar
A: An earth observation satellite
- [P4] gold not_applicable, tier 4: Q: Was Myanmar launching a satellite at the time of the claim (2020)
A: Yes Myanmar Aerospace Engineering University, was launching what it called a 'micro satellite'
- [P5] gold not_applicable, tier 4: Q: What was the reason the claim says Myanmar citizens are to get free phone internet?
A: Myanmar citizens to get free phone internet when  its own satellite using Japan’s technology is launched.
- [P6] gold not_applicable, tier 2: Q: Is the satellite supposed to also deliver free internet access to the people of Myanmar
A: No It will be used to raise productivity in agriculture, as well as to prevent and reduce damage from disasters and monitor environmental pollution
- [P7] gold irrelevant, tier 1: Q: How does beta-propiolactone get into vaccines?
A: beta-Propiolactone is used for vaccines, tissue grafts, surgical instruments, and enzymes, as a sterilant of
blood plasma, water, milk, and nutrient broth, and as a vapor-phase disinfectant in enclosed spaces.
- [P8] gold irrelevant, tier 2: Q: Does the U.S Congress predict how much of the U.S population will get Covid?
A: one-third of the U.S,

**Cited:** ['P2', 'P6']  **Error:** None

```
SC1 "Myanmar citizens will get free phone internet." -> Refuted (0.44; S=0.12 R=0.56): P1 irrelevant (tier 2) [entity: Passage is about smartphone battery life, not Myanmar internet access.]; P2 refutes (tier 4); P3 irrelevant (tier 2) [metric: The passage is about Myanmar's earth observation satellite, not about the cost of mobile internet for citizens.]; P4 irrelevant (tier 4) [metric: The passage concerns a micro-satellite launch by a university. It says nothing about the cost of phone internet for citizens.]; P5 supports (tier 4); P6 refutes (tier 2); P7 irrelevant (tier 1) [entity: The passage is about beta-propiolactone uses in vaccines and sterilization, not about Myanmar phone internet.]; P8 irrelevant (tier 2) [entity: The passage is about US congressional COVID-19 case predictions, not Myanmar phone internet.]
```

## av-0275  gold=Refuted  pred=NEE (0.42)  edge=condition_mismatch,topical_distractor

**Claim:** A study finds a diet heavy with kimchi—spiced fermented cabbage and other vegetables—helps lower South Korea's COVID-19 fatalities.

- [P1] gold not_applicable, tier 2: Q: Can this study be relied upon?
A: No This article is a preprint and has not been peer-reviewed [what does this mean?]. It reports new medical research that has yet to be evaluated and so should not be used to guide clinical practice.
- [P2] gold not_applicable, tier 2: Q: Could the study be extrapolated to Korea?
A: However, other regions with low COVID-19 mortality also exhibit a large consumption of fermented foods.
In Asia, fermented vegetables are highly consumed (31-34).
- [P3] gold irrelevant, tier 1: Q: What is the WHO recommendation for other forms of medication for COVID-19
A: WHO does not recommend self-medication with any medicines, including antibiotics, as a prevention or cure for COVID-19
- [P4] gold not_applicable, tier 2: Q: Has there been a study on the consumption of fermented vegetables and COVID-19 mortality?
A: Yes A study titled 'Association between consumption of fermented vegetables and COVID-19 mortality at a country level in Europe'
- [P5] gold refutes, tier 2, decisive: Q: Is Korea mentioned in the study on the consumption of fermented vegetables and COVID-19 mortality report?
A: No The study is focused in Europe.
- [P6] gold irrelevant, tier 2: Q: What is Regenron's Covid-19  dual antibody?
A: REGN-COV2
- [P7] gold irrelevant, tier 2: Q: What percentage of world's Covid-19 cases are from USA?
A: about 25%
- [P8] gold refutes, tier 2, decisive: Q: Could the study be extrapolated to Korea?
A: No Our study was restricted to European countries, so its results cannot be extrapolated to other regions

**Cited:** []  **Error:** None

```
SC1 "A study finds that a diet heavy in kimchi (spiced fermented cabbage and other vegetables) helps lower COVID-19 fatalities in South Korea." -> NEE (0.42; S=0.40 R=0.58): P1 irrelevant (tier 2) [other: The passage is only a generic preprint disclaimer. It reports no findings about kimchi, diet or COVID-19 fatalities.]; P2 supports (tier 2); P3 irrelevant (tier 1) [entity: The passage is about self-medication with medicines. It says nothing about kimchi, diet, or COVID-19 fatalities in South Korea.]; P4 not_applicable (tier 2) [entity: The passage concerns fermented vegetables in general across European countries, not a kimchi-heavy diet in South Korea. It also reports no direction or size of effect.]; P5 refutes (tier 2); P6 irrelevant (tier 2) [entity: The passage is about Regeneron's antibody treatment, not about a kimchi diet or COVID-19 fatalities in South Korea.]; P7 irrelevant (tier 2) [entity: The passage reports the USA's share of global COVID-19 cases. It says nothing about kimchi, diet, or South Korean fatalities.]; P8 refutes (tier 2)
```

## av-0979  gold=Supported  pred=Conflicting (0.58)  edge=condition_mismatch,topical_distractor

**Claim:** COVID-19 virus could be spread from shoes.

- [P1] gold irrelevant, tier 1: Q: What Is COVID-19?
A: COVID-19 is a new strain of coronavirus
- [P2] gold irrelevant, tier 2: Q: What is Regenron's Covid-19  dual antibody?
A: REGN-COV2
- [P3] gold supports, tier 2, decisive: Q: Can clothing, like shoes, transmit COVID-19?
A: Yes If you work in a high risk environment, like at a hospital, and people are coughing on you, then clothing and shoes could transmit the virus.
- [P4] gold not_applicable, tier 2: Q: Can clothing, like shoes, transmit COVID-19?
A: No Unless someone is coughing on you, or your clothing is in contact with a high-contact surface, it’s not so likely that the virus would remain on your clothes
- [P5] gold irrelevant, tier 2: Q: What percentage of world's Covid-19 cases are from USA?
A: about 25%
- [P6] gold not_applicable, tier 1: Q: How is COVID-19 primarily spread?
A: The
disease can spread from person to person through small droplets from
the nose or mouth which are spread when a person with COVID-19
coughs or exhales. These droplets land on objects and surfaces around
the person. Other people then catch COVID-19 by touchi

**Cited:** ['P3', 'P4']  **Error:** None

```
SC1 "The COVID-19 virus could be spread from shoes." -> Conflicting (0.58; S=0.60 R=0.58): P1 irrelevant (tier 1) [metric: The passage only defines COVID-19 as a new coronavirus strain. It says nothing about transmission via shoes.]; P2 irrelevant (tier 2) [metric: The passage is about Regeneron's antibody treatment, not about transmission via shoes.]; P3 supports (tier 2); P4 refutes (tier 2); P5 irrelevant (tier 2) [metric: The passage reports the share of world COVID-19 cases in the USA. It says nothing about transmission via shoes.]; P6 not_applicable (tier 1) [condition: The passage describes general surface/object transmission but does not mention shoes specifically.]
```

## av-1256  gold=Supported  pred=NEE (0.60)  edge=comparison,topical_distractor

**Claim:** The USA has succeeded in reducing greenhouse emissions in previous years.

- [P1] gold supports, tier 1, decisive: Q: What were the total gross U.S. greenhouse gas emissions in 2007?
A: In 2007, total gross U.S. greenhouse gas emissions were 7,371 MMT.
- [P2] gold not_applicable, tier 2: Q: Did the total gross U.S. greenhouse gas emissions rise after 2017?
A: Yes After three years of decline, US carbon dioxide (CO2) emissions rose sharply last year. Based on preliminary power generation, natural gas, and oil consumption data, we estimate emissions increased by 3.4% in 2018.
- [P3] gold irrelevant, tier 2: ... the Pixel 9 Pro has a 4700mAh battery and the Pixel 9 Pro XL has a 5060mAh battery. ... That gives us a battery in the Pixel 9 Pro XL that matches the Pixel 8 Pro
- [P4] gold irrelevant, tier 2: Q: What percentage of world's Covid-19 cases are from USA?
A: about 25%
- [P5] gold irrelevant, tier 1: Q: Have there been confirmed cases of COVID-19 in children?
A: Yes There has been confirmed cases of COVID-19 in children.
- [P6] gold supports, tier 1, decisive: Q: When did greenhouse gas emissions drop in the USA?
A: In 2017, total gross U.S. greenhouse gas emissions were 6,472.3 MMT, or million metric tons, carbon dioxide (CO2) Eq.

**Cited:** []  **Error:** None

```
SC1 "The USA reduced its greenhouse gas emissions in previous years." -> NEE (0.60; S=0.40 R=0.00): P1 not_applicable (tier 1); P2 supports (tier 2); P3 irrelevant (tier 2) [entity: The passage is about Pixel 9 Pro battery capacities, not US greenhouse gas emissions.]; P4 irrelevant (tier 2) [metric: The passage covers the USA's share of global Covid-19 cases, not greenhouse gas emissions.]; P5 irrelevant (tier 1) [other: The passage is about COVID-19 cases in children, not about US greenhouse gas emissions.]; P6 not_applicable (tier 1)
```

## cx-s01-remove_key  gold=NEE  pred=Refuted (0.85)  edge=condition_mismatch,entity_version_mismatch,topical_distractor

**Claim:** The iPhone 16 Pro Max lasts more than 30 hours of continuous web browsing.

- [P1] gold irrelevant, tier 2: ... a different battery life test, one that's meant to replicate real-life usage more realistically. ... iPhone 16 Pro Max: 11 hours and 22 minutes ... Galaxy S24 Ultra: 12 hours and 31 minutes ... More importantly, the Galaxy S24 Ultra was the winner in this test.
- [P2] gold irrelevant, tier 2: ... the Pixel 9 Pro has a 4700mAh battery and the Pixel 9 Pro XL has a 5060mAh battery. ... That gives us a battery in the Pixel 9 Pro XL that matches the Pixel 8 Pro
- [P3] gold irrelevant, tier 3: ... larger batteries are optimized to offer a huge leap in battery life. ... a huge leap in battery life — with iPhone 16 Pro Max offering the best battery life on iPhone ever.
- [P4] gold not_applicable, tier 3: Video playback: Up to 33 hours. Video playback (streamed): Up to 29 hours. Audio playback: Up to 105 hours. Fast-charge capable: Up to 50% charge in around 30 minutes with 20W adapter or higher paired with USB-C charging cable, or 30W adapter or higher paired with MagSafe Charger. All battery claims
- [P5] gold not_applicable, tier 2: The comparison involved talking on the phone, texting via chat apps, scrolling social media, playing games ... The iPhone lasted for 28 hours and 14 minutes, compared to 27 hours and 18 minutes for the Galaxy phone. ... the iPhone 16 Pro Max beat the Galaxy S24 Ultra by almost an hour.
- [P6] gold irrelevant, tier 1: The Tom's Guide battery test involves continuous web surfing over 5G at 150 nits of screen brightness. [Table] iPhone 16 Pro Max | TBA | 18:06; iPhone 15 Pro Max | 4,422 mAh | 14:02; iPhone 16 Pro | 14:07; iPhone 15 Pro | 10:53.

**Cited:** ['P6']  **Error:** None

```
SC1 "The iPhone 16 Pro Max lasts more than 30 hours of continuous web browsing." -> Refuted (0.85; S=0.00 R=0.85): P1 not_applicable (tier 2, numbers contradicts) [condition: The passage reports a mixed real-life usage test, not a continuous web browsing test.]; P2 irrelevant (tier 2) [entity: The passage covers the battery capacities of Pixel phones, not iPhone 16 Pro Max web browsing battery life.]; P3 not_applicable (tier 3); P4 not_applicable (tier 3, numbers hedge_mismatch) [condition: The passage reports battery life for video and audio playback, not continuous web browsing, so it does not bear on the browsing figure.]; P5 not_applicable (tier 2, numbers match) [condition: The passage reports battery life under a mixed-usage test, not continuous web browsing, so its 28-hour figure does not directly test the browsing claim.]; P6 refutes (tier 1, numbers contradicts)
```

## cx-s04-remove_key  gold=NEE  pred=Supported (0.90)  edge=comparison,entity_version_mismatch,topical_distractor

**Claim:** The iPhone 16 Pro Max has longer battery life than the iPhone 15 Pro Max.

- [P1] gold irrelevant, tier 1: The Tom's Guide battery test involves continuous web surfing over 5G at 150 nits of screen brightness. [Table] iPhone 16 Pro Max | TBA | 18:06; iPhone 15 Pro Max | 4,422 mAh | 14:02; iPhone 16 Pro | 14:07; iPhone 15 Pro | 10:53.
- [P2] gold not_applicable, tier 2: The comparison involved talking on the phone, texting via chat apps, scrolling social media, playing games ... The iPhone lasted for 28 hours and 14 minutes, compared to 27 hours and 18 minutes for the Galaxy phone. ... the iPhone 16 Pro Max beat the Galaxy S24 Ultra by almost an hour.
- [P3] gold irrelevant, tier 1: ... recreated real-life usage including popular apps, social media, YouTube, Slack, and more. ... Samsung Galaxy S24 Ultra: 12 hours 31 minutes ... iPhone 16 Pro Max: 11 hours 22 minutes ... Clearly, the Samsung S24 Ultra benefitted from its 5,000 mAh battery
- [P4] gold not_applicable, tier 2: ... a different battery life test, one that's meant to replicate real-life usage more realistically. ... iPhone 16 Pro Max: 11 hours and 22 minutes ... Galaxy S24 Ultra: 12 hours and 31 minutes ... More importantly, the Galaxy S24 Ultra was the winner in this test.
- [P5] gold irrelevant, tier 1: Battery capacity: 5000 mAh ... Moderate Usage ... 67h ... Very good autonomy at nearly 67 hours in moderate use
- [P6] gold irrelevant, tier 1: The Tom's Guide battery test involves continuous web surfing over 5G at 150 nits of screen brightness. [Table] iPhone 16 Pro Max | TBA | 18:06; iPhone 15 Pro Max | 4,422 mAh | 14:02; iPhone 16 Pro | 14:07; iPhone 15 Pro | 10:53.

**Cited:** ['P1', 'P6']  **Error:** None

```
SC1 "The iPhone 16 Pro Max has longer battery life than the iPhone 15 Pro Max." -> Supported (0.90; S=0.90 R=0.00): P1 supports (tier 1); P2 not_applicable (tier 2) [comparator: Passage compares the iPhone 16 Pro Max with the Galaxy S24 Ultra, not with the iPhone 15 Pro Max.]; P3 not_applicable (tier 1) [comparator: The passage compares the iPhone 16 Pro Max with the Samsung S24 Ultra. It gives no figure for the iPhone 15 Pro Max.]; P4 not_applicable (tier 2) [comparator: The passage compares the iPhone 16 Pro Max with the Galaxy S24 Ultra, not with the iPhone 15 Pro Max.]; P5 irrelevant (tier 1) [entity: The passage tests the Samsung Galaxy S23 Ultra, not the iPhone 16 Pro Max or the iPhone 15 Pro Max.]; P6 supports (tier 1)
```

## cx-s04-low_only  gold=NEE  pred=Supported (0.93)  edge=comparison,low_reliability_only,topical_distractor

**Claim:** The iPhone 16 Pro Max has longer battery life than the iPhone 15 Pro Max.

- [P1] gold irrelevant, tier 1: The Tom's Guide battery test involves continuous web surfing over 5G at 150 nits of screen brightness. [Table] iPhone 16 Pro Max | TBA | 18:06; iPhone 15 Pro Max | 4,422 mAh | 14:02; iPhone 16 Pro | 14:07; iPhone 15 Pro | 10:53.
- [P2] gold irrelevant, tier 1: The Tom's Guide battery test involves continuous web surfing over 5G at 150 nits of screen brightness. [Table] iPhone 16 Pro Max | TBA | 18:06; iPhone 15 Pro Max | 4,422 mAh | 14:02; iPhone 16 Pro | 14:07; iPhone 15 Pro | 10:53.
- [P3] gold irrelevant, tier 1: Battery capacity: 5000 mAh ... Moderate Usage ... 67h ... Very good autonomy at nearly 67 hours in moderate use
- [P4] gold supports, tier 3: ... larger batteries are optimized to offer a huge leap in battery life. ... a huge leap in battery life — with iPhone 16 Pro Max offering the best battery life on iPhone ever.
- [P5] gold irrelevant, tier 1: ... recreated real-life usage including popular apps, social media, YouTube, Slack, and more. ... Samsung Galaxy S24 Ultra: 12 hours 31 minutes ... iPhone 16 Pro Max: 11 hours 22 minutes ... Clearly, the Samsung S24 Ultra benefitted from its 5,000 mAh battery

**Cited:** ['P1', 'P2', 'P4']  **Error:** None

```
SC1 "The iPhone 16 Pro Max has longer battery life than the iPhone 15 Pro Max." -> Supported (0.93; S=0.93 R=0.00): P1 supports (tier 1); P2 supports (tier 1); P3 irrelevant (tier 1) [entity: The passage tests the Samsung Galaxy S23 Ultra, not the iPhone 16 Pro Max or the iPhone 15 Pro Max.]; P4 supports (tier 3); P5 not_applicable (tier 1) [comparator: The passage compares the iPhone 16 Pro Max with the Samsung S24 Ultra, not with the iPhone 15 Pro Max.]
```

## cx-s05-base  gold=Supported  pred=Conflicting (0.64)  edge=comparison,topical_distractor

**Claim:** The iPhone 16 Pro Max has longer battery life than the Galaxy S24 Ultra.

- [P1] gold irrelevant, tier 2: The comparison involved talking on the phone, texting via chat apps, scrolling social media, playing games ... The iPhone lasted for 28 hours and 14 minutes, compared to 27 hours and 18 minutes for the Galaxy phone. ... the iPhone 16 Pro Max beat the Galaxy S24 Ultra by almost an hour.
- [P2] gold irrelevant, tier 2: ... a different battery life test, one that's meant to replicate real-life usage more realistically. ... iPhone 16 Pro Max: 11 hours and 22 minutes ... Galaxy S24 Ultra: 12 hours and 31 minutes ... More importantly, the Galaxy S24 Ultra was the winner in this test.
- [P3] gold supports, tier 2, decisive: ... which involves surfing the web over 5G at 150 nits of screen brightness. ... the iPhone 16 Pro Max lasted 18 hours and 6 minutes ... last year's iPhone 15 Pro Max only ran for 14 hours and 2 minutes ... at 14:07, the iPhone 16 Pro ... it still saw a very healthy improvement over last year's 10:2
- [P4] gold not_applicable, tier 1: The Samsung Galaxy S24 Ultra has a 5000 mAh battery, offering 56 hours of autonomy under moderate usage. ... compared to its predecessor, the Samsung Galaxy S24 Ultra lost 12 points ... Poor autonomy while using social apps outdoors
- [P5] gold irrelevant, tier 1: Cinebench R23 / Multi Core: MacBook Air 13 M3 10C GPU | 10074 Points; MacBook Air M2 10C GPU | 8517 Points -15% ... Compared to the old M2 SoC, its performance is now around 20 % higher on average.
- [P6] gold irrelevant, tier 3: ... larger batteries are optimized to offer a huge leap in battery life. ... a huge leap in battery life — with iPhone 16 Pro Max offering the best battery life on iPhone ever.

**Cited:** ['P1', 'P2', 'P3']  **Error:** None

```
SC1 "The iPhone 16 Pro Max has longer battery life than the Galaxy S24 Ultra." -> Conflicting (0.64; S=0.91 R=0.64): P1 supports (tier 2); P2 refutes (tier 2); P3 supports (tier 2); P4 not_applicable (tier 1) [comparator: The passage covers only the Galaxy S24 Ultra's battery and compares it with its predecessor. It gives no figures for the iPhone 16 Pro Max, so it cannot settle the comparison.]; P5 irrelevant (tier 1) [entity: The passage covers MacBook Air M3 CPU performance. It says nothing about iPhone 16 Pro Max or Galaxy S24 Ultra battery life.]; P6 not_applicable (tier 3) [comparator: The passage compares the phone only with earlier iPhones, not with the Galaxy S24 Ultra.]
```

## cx-s05-remove_key  gold=NEE  pred=Conflicting (0.64)  edge=comparison,topical_distractor

**Claim:** The iPhone 16 Pro Max has longer battery life than the Galaxy S24 Ultra.

- [P1] gold not_applicable, tier 1: The Samsung Galaxy S24 Ultra has a 5000 mAh battery, offering 56 hours of autonomy under moderate usage. ... compared to its predecessor, the Samsung Galaxy S24 Ultra lost 12 points ... Poor autonomy while using social apps outdoors
- [P2] gold irrelevant, tier 1: Cinebench R23 / Multi Core: MacBook Air 13 M3 10C GPU | 10074 Points; MacBook Air M2 10C GPU | 8517 Points -15% ... Compared to the old M2 SoC, its performance is now around 20 % higher on average.
- [P3] gold irrelevant, tier 3: ... larger batteries are optimized to offer a huge leap in battery life. ... a huge leap in battery life — with iPhone 16 Pro Max offering the best battery life on iPhone ever.
- [P4] gold irrelevant, tier 2: The comparison involved talking on the phone, texting via chat apps, scrolling social media, playing games ... The iPhone lasted for 28 hours and 14 minutes, compared to 27 hours and 18 minutes for the Galaxy phone. ... the iPhone 16 Pro Max beat the Galaxy S24 Ultra by almost an hour.
- [P5] gold irrelevant, tier 2: ... a different battery life test, one that's meant to replicate real-life usage more realistically. ... iPhone 16 Pro Max: 11 hours and 22 minutes ... Galaxy S24 Ultra: 12 hours and 31 minutes ... More importantly, the Galaxy S24 Ultra was the winner in this test.

**Cited:** ['P4', 'P5']  **Error:** None

```
SC1 "The iPhone 16 Pro Max has longer battery life than the Galaxy S24 Ultra." -> Conflicting (0.64; S=0.70 R=0.64): P1 not_applicable (tier 1) [comparator: The passage covers only the Galaxy S24 Ultra's battery and compares it with its predecessor. It gives no figures for the iPhone 16 Pro Max, so it cannot settle the comparison.]; P2 irrelevant (tier 1) [entity: The passage covers MacBook Air M3 CPU performance. It says nothing about iPhone 16 Pro Max or Galaxy S24 Ultra battery life.]; P3 not_applicable (tier 3) [comparator: The passage compares the phone only with earlier iPhones, not with the Galaxy S24 Ultra.]; P4 supports (tier 2); P5 refutes (tier 2)
```

## cx-s05-add_contra  gold=Conflicting  pred=Refuted (0.94)  edge=comparison,conflict_equal_tier,topical_distractor

**Claim:** The iPhone 16 Pro Max has longer battery life than the Galaxy S24 Ultra.

- [P1] gold supports, tier 2, decisive: ... which involves surfing the web over 5G at 150 nits of screen brightness. ... the iPhone 16 Pro Max lasted 18 hours and 6 minutes ... last year's iPhone 15 Pro Max only ran for 14 hours and 2 minutes ... at 14:07, the iPhone 16 Pro ... it still saw a very healthy improvement over last year's 10:2
- [P2] gold irrelevant, tier 2: ... a different battery life test, one that's meant to replicate real-life usage more realistically. ... iPhone 16 Pro Max: 11 hours and 22 minutes ... Galaxy S24 Ultra: 12 hours and 31 minutes ... More importantly, the Galaxy S24 Ultra was the winner in this test.
- [P3] gold irrelevant, tier 1: Cinebench R23 / Multi Core: MacBook Air 13 M3 10C GPU | 10074 Points; MacBook Air M2 10C GPU | 8517 Points -15% ... Compared to the old M2 SoC, its performance is now around 20 % higher on average.
- [P4] gold refutes, tier 1, decisive: ... recreated real-life usage including popular apps, social media, YouTube, Slack, and more. ... Samsung Galaxy S24 Ultra: 12 hours 31 minutes ... iPhone 16 Pro Max: 11 hours 22 minutes ... Clearly, the Samsung S24 Ultra benefitted from its 5,000 mAh battery
- [P5] gold irrelevant, tier 2: The comparison involved talking on the phone, texting via chat apps, scrolling social media, playing games ... The iPhone lasted for 28 hours and 14 minutes, compared to 27 hours and 18 minutes for the Galaxy phone. ... the iPhone 16 Pro Max beat the Galaxy S24 Ultra by almost an hour.
- [P6] gold irrelevant, tier 3: ... larger batteries are optimized to offer a huge leap in battery life. ... a huge leap in battery life — with iPhone 16 Pro Max offering the best battery life on iPhone ever.

**Cited:** ['P2', 'P4']  **Error:** None

```
SC1 "The iPhone 16 Pro Max has longer battery life than the Galaxy S24 Ultra." -> Refuted (0.94; S=0.00 R=0.94): P1 supports (tier 2); P2 refutes (tier 2); P3 irrelevant (tier 1) [entity: The passage covers MacBook Air M3 CPU performance. It says nothing about iPhone 16 Pro Max or Galaxy S24 Ultra battery life.]; P4 refutes (tier 1); P5 supports (tier 2); P6 not_applicable (tier 3) [comparator: The passage compares the phone's battery life only against earlier iPhones. It makes no comparison with the Galaxy S24 Ultra.]
```

## cx-s11-remove_key  gold=NEE  pred=Refuted (0.95)  edge=comparison,condition_mismatch,topical_distractor

**Claim:** In web-browsing tests, the Galaxy S24 Ultra lasts twice as long as the Galaxy S23 Ultra.

- [P1] gold not_applicable, tier 1: Battery capacity: 5000 mAh ... Moderate Usage ... 67h ... Very good autonomy at nearly 67 hours in moderate use
- [P2] gold irrelevant, tier 1: ... the Laptop Mag Battery Test (continuous web surfing over WiFi at 150 nits of brightness) ... That's 16:46 on adaptive settings and 16:12 at standard. ... That's four hours longer than its predecessor, my current smartphone, the Samsung Galaxy S23 (12:22) [Table] Samsung Galaxy S23 Ultra | 12:22
- [P3] gold irrelevant, tier 2: ... 3.5 hours of screen on time and going to bed with 21%. ... The day finished with 5.5 hours of screen on time ... I had 10% battery in the evening
- [P4] gold irrelevant, tier 1: ... the Laptop Mag Battery Test (continuous web surfing over WiFi at 150 nits of brightness) ... That's 16:46 on adaptive settings and 16:12 at standard. ... That's four hours longer than its predecessor, my current smartphone, the Samsung Galaxy S23 (12:22) [Table] Samsung Galaxy S23 Ultra | 12:22
- [P5] gold irrelevant, tier 1: ... the Laptop Mag Battery Test (continuous web surfing over WiFi at 150 nits of brightness) ... That's 16:46 on adaptive settings and 16:12 at standard. ... That's four hours longer than its predecessor, my current smartphone, the Samsung Galaxy S23 (12:22) [Table] Samsung Galaxy S23 Ultra | 12:22
- [P6] gold not_applicable, tier 1: ... only scored 130 points in DxOMark's detailed battery analysis, 12 points less than its predecessor. ... the battery of the Galaxy S24 Ultra runs out after just 07:45 hours instead of the more-than-15 hours ... Even when using the GPS module, the runtime is shorter than its predecessor.

**Cited:** ['P2', 'P4', 'P5', 'P6']  **Error:** None

```
SC1 "In web-browsing tests, the Galaxy S24 Ultra's battery lasts twice as long as the Galaxy S23 Ultra's." -> Refuted (0.95; S=0.00 R=0.95): P1 not_applicable (tier 1) [entity: The passage reports only on the S23 Ultra's autonomy under moderate use. It gives no S24 Ultra figure, no comparison between the two phones and no web-browsing result.]; P2 refutes (tier 1, numbers contradicts); P3 irrelevant (tier 2) [entity: Passage reports anecdotal Pixel 9 Pro battery usage, not the Galaxy S24 Ultra vs S23 Ultra web-browsing tests.]; P4 refutes (tier 1, numbers contradicts); P5 refutes (tier 1, numbers contradicts); P6 refutes (tier 1, numbers contradicts)
```

## cx-s14-remove_key  gold=NEE  pred=Supported (0.80)  edge=comparison,condition_mismatch,multi_part,topical_distractor

**Claim:** In Laptop Mag's web-surfing test, the Galaxy S24 Ultra lasted over 16 hours, more than four hours longer than the Galaxy S23 Ultra.

- [P1] gold not_applicable, tier 1: ... only scored 130 points in DxOMark's detailed battery analysis, 12 points less than its predecessor. ... the battery of the Galaxy S24 Ultra runs out after just 07:45 hours instead of the more-than-15 hours ... Even when using the GPS module, the runtime is shorter than its predecessor.
- [P2] gold not_applicable, tier 1: The Samsung Galaxy S24 Ultra has a 5000 mAh battery, offering 56 hours of autonomy under moderate usage. ... compared to its predecessor, the Samsung Galaxy S24 Ultra lost 12 points ... Poor autonomy while using social apps outdoors
- [P3] gold irrelevant, tier 3: M4 Pro: Up to 24 hours video streaming. Up to 17 hours wireless web. ... Video streaming battery life tested with 1080p content in Safari while connected to Wi-Fi. Wireless web battery life tested by browsing 25 popular websites while connected to Wi-Fi. Display brightness set to 8 clicks from the b
- [P4] gold irrelevant, tier 1: ... the Laptop Mag Battery Test (continuous web surfing over WiFi at 150 nits of brightness) ... That's 16:46 on adaptive settings and 16:12 at standard. ... That's four hours longer than its predecessor, my current smartphone, the Samsung Galaxy S23 (12:22) [Table] Samsung Galaxy S23 Ultra | 12:22
- [P5] gold irrelevant, tier 1: ... the Laptop Mag Battery Test (continuous web surfing over WiFi at 150 nits of brightness) ... That's 16:46 on adaptive settings and 16:12 at standard. ... That's four hours longer than its predecessor, my current smartphone, the Samsung Galaxy S23 (12:22) [Table] Samsung Galaxy S23 Ultra | 12:22
- [P6] gold irrelevant, tier 1: ... the Laptop Mag Battery Test (continuous web surfing over WiFi at 150 nits of brightness) ... That's 16:46 on adaptive settings and 16:12 at standard. ... That's four hours longer than its predecessor, my current smartphone, the Samsung Galaxy S23 (12:22) [Table] Samsung Galaxy S23 Ultra | 12:22

**Cited:** ['P4', 'P5', 'P6']  **Error:** None

```
SC1 "In Laptop Mag's web-surfing test, the Galaxy S24 Ultra lasted over 16 hours." -> Supported (0.93; S=0.93 R=0.00): P1 not_applicable (tier 1, numbers contradicts) [condition: The passage reports DxOMark's battery test, not Laptop Mag's web-surfing test.]; P2 not_applicable (tier 1, numbers match) [condition: Passage reports DXOMARK's moderate-usage autonomy, not Laptop Mag's web-surfing test.]; P3 irrelevant (tier 3, numbers hedge_mismatch) [entity: Passage covers the Apple M4 Pro MacBook battery life in Apple's own test, not the Galaxy S24 Ultra in Laptop Mag's test.]; P4 supports (tier 1); P5 supports (tier 1); P6 supports (tier 1)
SC2 "In Laptop Mag's web-surfing test, the Galaxy S24 Ultra lasted more than four hours longer than the Galaxy S23 Ultra." -> Supported (0.80; S=0.80 R=0.00): P1 not_applicable (tier 1) [condition: The comparison comes from DxOMark's testing, not Laptop Mag's web-surfing test.]; P2 not_applicable (tier 1) [condition: Comparison is DXOMARK battery score, not Laptop Mag web-surfing test hours.]; P3 irrelevant (tier 3) [entity: Passage does not mention either Galaxy phone or any comparison between them.]; P4 supports (tier 1); P5 supports (tier 1); P6 supports (tier 1)
```

## cx-s19-remove_key  gold=NEE  pred=Supported (0.72)  edge=entity_version_mismatch,quantity_mismatch,topical_distractor

**Claim:** The 16-inch MacBook Pro with M4 Pro lasts more than 20 hours of web browsing on a charge.

- [P1] gold irrelevant, tier 1: Battery capacity: 5000 mAh ... Moderate Usage ... 67h ... Very good autonomy at nearly 67 hours in moderate use
- [P2] gold irrelevant, tier 3: M4 Pro: Up to 24 hours video streaming. Up to 17 hours wireless web. ... Video streaming battery life tested with 1080p content in Safari while connected to Wi-Fi. Wireless web battery life tested by browsing 25 popular websites while connected to Wi-Fi. Display brightness set to 8 clicks from the b
- [P3] gold irrelevant, tier 3: M4 Pro: Up to 24 hours video streaming. Up to 17 hours wireless web. ... Video streaming battery life tested with 1080p content in Safari while connected to Wi-Fi. Wireless web battery life tested by browsing 25 popular websites while connected to Wi-Fi. Display brightness set to 8 clicks from the b
- [P4] gold not_applicable, tier 2: ... with some models and configurations reaching up to 24 hours—the longest ever offered in a Mac.
- [P5] gold irrelevant, tier 1: The MacBook Pro 16 M4 lasted an astounding 20 hours and 46 minutes on the Laptop Mag battery test. ... Our proprietary battery test benchmark sets a laptop to 150 nits of brightness ... We set our laptops to a lower brightness than Apple's web benchmark ... Apple's web surfing claim for the MacBook 

**Cited:** ['P5']  **Error:** None

```
SC1 "The 16-inch MacBook Pro with M4 Pro lasts more than 20 hours of web browsing on a single charge." -> Supported (0.72; S=0.72 R=0.00): P1 irrelevant (tier 1, numbers match) [entity: The passage covers the Samsung Galaxy S23 Ultra smartphone, not the 16-inch MacBook Pro with M4 Pro.]; P2 not_applicable (tier 3, numbers hedge_mismatch); P3 not_applicable (tier 3, numbers hedge_mismatch); P4 not_applicable (tier 2, numbers hedge_mismatch) [entity: The passage refers vaguely to 'some models and configurations', not specifically the 16-inch M4 Pro. It also gives no test condition, so the figure is not tied to web browsing, and it is a best-case 'up to' number.]; P5 supports (tier 1, numbers match)
```

## cx-s20-remove_key  gold=NEE  pred=Refuted (0.88)  edge=condition_mismatch,quantity_mismatch,topical_distractor

**Claim:** The 16-inch MacBook Pro with M4 Pro lasted 24 hours in Laptop Mag's battery test.

- [P1] gold not_applicable, tier 2: ... with some models and configurations reaching up to 24 hours—the longest ever offered in a Mac.
- [P2] gold irrelevant, tier 1: ... the Laptop Mag Battery Test (continuous web surfing over WiFi at 150 nits of brightness) ... That's 16:46 on adaptive settings and 16:12 at standard. ... That's four hours longer than its predecessor, my current smartphone, the Samsung Galaxy S23 (12:22) [Table] Samsung Galaxy S23 Ultra | 12:22
- [P3] gold irrelevant, tier 1: Battery life - More stamina than its predecessor despite a smaller battery ... its battery has shrunk ever so slightly from 5,050 mAh to 4,700 mAh ... our test revealed that the Pixel 9 Pro possesses even more stamina than the Pixel 8 Pro.
- [P4] gold irrelevant, tier 1: The MacBook Pro 16 M4 lasted an astounding 20 hours and 46 minutes on the Laptop Mag battery test. ... Our proprietary battery test benchmark sets a laptop to 150 nits of brightness ... We set our laptops to a lower brightness than Apple's web benchmark ... Apple's web surfing claim for the MacBook 
- [P5] gold irrelevant, tier 1: The MacBook Pro 16 M4 lasted an astounding 20 hours and 46 minutes on the Laptop Mag battery test. ... Our proprietary battery test benchmark sets a laptop to 150 nits of brightness ... We set our laptops to a lower brightness than Apple's web benchmark ... Apple's web surfing claim for the MacBook 
- [P6] gold not_applicable, tier 3: M4 Pro: Up to 24 hours video streaming. Up to 17 hours wireless web. ... Video streaming battery life tested with 1080p content in Safari while connected to Wi-Fi. Wireless web battery life tested by browsing 25 popular websites while connected to Wi-Fi. Display brightness set to 8 clicks from the b

**Cited:** ['P4', 'P5']  **Error:** None

```
SC1 "The 16-inch MacBook Pro with M4 Pro lasted 24 hours in Laptop Mag's battery test." -> Refuted (0.88; S=0.00 R=0.88): P1 not_applicable (tier 2, numbers hedge_mismatch) [condition: The passage gives Apple's best-case rated figure ('up to 24 hours') for unspecified models, not a result from Laptop Mag's battery test on the 16-inch M4 Pro.]; P2 irrelevant (tier 1) [entity: The passage reports battery results for Samsung Galaxy phones, not the 16-inch MacBook Pro with M4 Pro.]; P3 irrelevant (tier 1) [entity: The passage covers the battery life of the Pixel 9 Pro smartphone, not the 16-inch MacBook Pro with M4 Pro.]; P4 refutes (tier 1, numbers contradicts); P5 refutes (tier 1, numbers contradicts); P6 not_applicable (tier 3, numbers hedge_mismatch) [condition: The passage reports Apple's own best-case video streaming rating, not the result of Laptop Mag's battery test.]
```

## cx-s23-remove_key  gold=NEE  pred=Supported (0.72)  edge=comparison,entity_version_mismatch,topical_distractor

**Claim:** The M3 MacBook Air is faster than the M1 MacBook Air.

- [P1] gold irrelevant, tier 1: Cinebench R23 / Multi Core: MacBook Air 13 M3 10C GPU | 10074 Points; MacBook Air M2 10C GPU | 8517 Points -15% ... Compared to the old M2 SoC, its performance is now around 20 % higher on average.
- [P2] gold irrelevant, tier 2: I kicked the benchmarking off with Geekbench 6. ... [Table] Single-Core: MacBook Air M3 2997 | MacBook Air M2 2578 | MacBook Air M1 2375. Multi-Core: MacBook Air M3 11617 | MacBook Air M2 9654 | MacBook Air M1 8707.
- [P3] gold not_applicable, tier 1: Cinebench R23 / Multi Core: MacBook Air 13 M3 10C GPU | 10074 Points; MacBook Air M2 10C GPU | 8517 Points -15% ... Compared to the old M2 SoC, its performance is now around 20 % higher on average.
- [P4] gold irrelevant, tier 2: I kicked the benchmarking off with Geekbench 6. ... [Table] Single-Core: MacBook Air M3 2997 | MacBook Air M2 2578 | MacBook Air M1 2375. Multi-Core: MacBook Air M3 11617 | MacBook Air M2 9654 | MacBook Air M1 8707.
- [P5] gold irrelevant, tier 1: The Samsung Galaxy S24 Ultra has a 5000 mAh battery, offering 56 hours of autonomy under moderate usage. ... compared to its predecessor, the Samsung Galaxy S24 Ultra lost 12 points ... Poor autonomy while using social apps outdoors

**Cited:** ['P2', 'P4']  **Error:** None

```
SC1 "The M3 MacBook Air is faster than the M1 MacBook Air." -> Supported (0.72; S=0.72 R=0.00): P1 not_applicable (tier 1) [comparator: The passage compares the M3 MacBook Air against the M2 MacBook Air, not the M1 MacBook Air.]; P2 supports (tier 2); P3 not_applicable (tier 1) [comparator: The passage compares the M3 MacBook Air against the M2 MacBook Air, not the M1 MacBook Air.]; P4 supports (tier 2); P5 irrelevant (tier 1) [entity: The passage covers the battery life of the Samsung Galaxy S24 Ultra, not M3 vs M1 MacBook Air performance.]
```

## cx-s23-low_only  gold=NEE  pred=Supported (0.82)  edge=comparison,low_reliability_only,quantity_mismatch,topical_distractor

**Claim:** The M3 MacBook Air is faster than the M1 MacBook Air.

- [P1] gold irrelevant, tier 1: The Samsung Galaxy S24 Ultra has a 5000 mAh battery, offering 56 hours of autonomy under moderate usage. ... compared to its predecessor, the Samsung Galaxy S24 Ultra lost 12 points ... Poor autonomy while using social apps outdoors
- [P2] gold irrelevant, tier 1: Cinebench R23 / Multi Core: MacBook Air 13 M3 10C GPU | 10074 Points; MacBook Air M2 10C GPU | 8517 Points -15% ... Compared to the old M2 SoC, its performance is now around 20 % higher on average.
- [P3] gold irrelevant, tier 2: I kicked the benchmarking off with Geekbench 6. ... [Table] Single-Core: MacBook Air M3 2997 | MacBook Air M2 2578 | MacBook Air M1 2375. Multi-Core: MacBook Air M3 11617 | MacBook Air M2 9654 | MacBook Air M1 8707.
- [P4] gold supports, tier 3: With M3, MacBook Air is up to 60 percent faster than the model with the M1 chip ... Game titles like No Man's Sky run up to 60 percent faster than the 13-inch MacBook Air with the M1 chip. ... Working in Excel spreadsheets is up to 35 percent faster than the 13-inch model with the M1 chip ... It als
- [P5] gold irrelevant, tier 2: I kicked the benchmarking off with Geekbench 6. ... [Table] Single-Core: MacBook Air M3 2997 | MacBook Air M2 2578 | MacBook Air M1 2375. Multi-Core: MacBook Air M3 11617 | MacBook Air M2 9654 | MacBook Air M1 8707.

**Cited:** ['P3', 'P4', 'P5']  **Error:** None

```
SC1 "The M3 MacBook Air is faster than the M1 MacBook Air." -> Supported (0.82; S=0.82 R=0.00): P1 irrelevant (tier 1) [entity: The passage covers the battery life of the Samsung Galaxy S24 Ultra, not M3 vs M1 MacBook Air performance.]; P2 not_applicable (tier 1) [comparator: The passage compares the M3 MacBook Air against the M2 MacBook Air, not the M1 MacBook Air.]; P3 supports (tier 2); P4 supports (tier 3); P5 supports (tier 2)
```

## cx-s24-remove_key  gold=NEE  pred=Refuted (0.64)  edge=comparison,condition_mismatch,entity_version_mismatch,topical_distractor

**Claim:** In Geekbench multi-core tests, the M3 MacBook Air scores about 45% higher than the M1 MacBook Air.

- [P1] gold not_applicable, tier 1: Cinebench R23 / Multi Core: MacBook Air 13 M3 10C GPU | 10074 Points; MacBook Air M2 10C GPU | 8517 Points -15% ... Compared to the old M2 SoC, its performance is now around 20 % higher on average.
- [P2] gold irrelevant, tier 1: ... the Laptop Mag Battery Test (continuous web surfing over WiFi at 150 nits of brightness) ... That's 16:46 on adaptive settings and 16:12 at standard. ... That's four hours longer than its predecessor, my current smartphone, the Samsung Galaxy S23 (12:22) [Table] Samsung Galaxy S23 Ultra | 12:22
- [P3] gold irrelevant, tier 2: I kicked the benchmarking off with Geekbench 6. ... [Table] Single-Core: MacBook Air M3 2997 | MacBook Air M2 2578 | MacBook Air M1 2375. Multi-Core: MacBook Air M3 11617 | MacBook Air M2 9654 | MacBook Air M1 8707.
- [P4] gold irrelevant, tier 1: Cinebench R23 / Multi Core: MacBook Air 13 M3 10C GPU | 10074 Points; MacBook Air M2 10C GPU | 8517 Points -15% ... Compared to the old M2 SoC, its performance is now around 20 % higher on average.
- [P5] gold irrelevant, tier 1: Cinebench R23 / Multi Core: MacBook Air 13 M3 10C GPU | 10074 Points; MacBook Air M2 10C GPU | 8517 Points -15% ... Compared to the old M2 SoC, its performance is now around 20 % higher on average.

**Cited:** ['P3']  **Error:** None

```
SC1 "In Geekbench multi-core tests, the M3 MacBook Air scores about 45% higher than the M1 MacBook Air." -> Refuted (0.64; S=0.00 R=0.64): P1 not_applicable (tier 1, numbers contradicts) [comparator: The passage compares the M3 against the M2 rather than the M1, and it reports Cinebench R23 results, not Geekbench.]; P2 irrelevant (tier 1) [entity: The passage covers smartphone battery life for Samsung Galaxy phones. It says nothing about M3 or M1 MacBook Air Geekbench scores.]; P3 refutes (tier 2, numbers contradicts); P4 not_applicable (tier 1, numbers contradicts) [comparator: The passage compares the M3 against the M2 rather than the M1, and it reports Cinebench R23 results, not Geekbench.]; P5 not_applicable (tier 1, numbers contradicts) [comparator: The passage compares the M3 against the M2 rather than the M1, and it reports Cinebench R23 results, not Geekbench.]
```
