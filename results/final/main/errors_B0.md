# Errors: B0

## av-0702  gold=NEE  pred=Refuted (0.85)  edge=topical_distractor

**Claim:** No single Covid-19 research has been sponsored in Nigeria

- [P1] gold not_applicable, tier 2: Q: Is there significant vaccine research in Nigeria?
A: There is no significant research and development activity in the country.
- [P2] gold not_applicable, tier 2: Q: Is there significant vaccine research in Nigeria?
A: Nigeria relies on imported active pharmaceutical ingredients as well as equipment used in drug manufacturing.
- [P3] gold irrelevant, tier 1: Q: Have there been confirmed cases of COVID-19 in children?
A: Yes There has been confirmed cases of COVID-19 in children.

**Cited:** []  **Error:** None

```
Nigeria has sponsored and conducted multiple COVID-19 research efforts. Examples include TETFund research grants, work by the Nigerian Institute of Medical Research, and ACEGID's sequencing of the first SARS-CoV-2 genome in Africa. Nigeria also took part in the WHO Solidarity Trial, which contradicts the claim that no research was sponsored.
```

## av-1162  gold=NEE  pred=Refuted (0.82)  edge=multi_part,partial_support

**Claim:** HHS has designated the coronavirus test as an essential health benefit. That means, by definition, it's covered in the private health insurance of every American, as well as covered by Medicare and Medicaid.

- [P1] gold supports, tier 1: Q: Does Medicare cover the Corona test?
A: Yes Medicare Part B (Medical Insurance) covers a test to see if you have coronavirus (officially called coronavirus disease 2019 or COVID-19).
- [P2] gold supports, tier 1: Q: Does Medicaid cover the corona test?
A: Yes “Our new code will help encourage doctors and laboratories to use these essential tests for patients who need them. At the same time, we are providing critical information to our 130 million beneficiaries, many of whom are understandably wondering what 
- [P3] gold supports, tier 3: Q: Is a corona test covered in the private health insurance of every American
A: Yes We are taking decisive action to help prevent the spread of this disease, to ensure that people have coverage for and access to needed testing, and to help patients who are infected receive the care and treatment th

**Cited:** []  **Error:** None

```
In March 2020 CMS said COVID-19 diagnostic testing would generally count as an essential health benefit. But ACA essential health benefit rules apply only to individual and small-group market plans, not large-employer, self-funded or short-term plans, so they do not guarantee coverage in every American's private insurance. Fact-checkers rated this Pence statement false or misleading for that reason; universal no-cost coverage came only later, through separate legislation (the Families First Act).
```

## av-0105  gold=NEE  pred=Supported (0.75)  edge=comparison,low_reliability_only,multi_part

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
Sweden never imposed a formal, legally enforced national lockdown, relying mostly on voluntary measures plus some restrictions such as gathering limits. Both in mid-2020, when this claim circulated (about 450–470 deaths per million versus about 560–620 for Spain, Italy and the UK), and cumulatively over the pandemic, Sweden's COVID-19 death rate per capita was lower than all three countries. Excess-mortality comparisons point the same way, though Sweden fared much worse than its Nordic neighbours.
```

## av-0622  gold=NEE  pred=Supported (0.72)  edge=multi_part,partial_support,topical_distractor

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
Buddy, a German Shepherd on Staten Island, New York, was announced by the USDA in June 2020 as the first dog in the United States confirmed to have SARS-CoV-2 infection. A pug in North Carolina (Winston) had a reported positive test earlier in a Duke study, but it was not confirmed by the USDA's national lab. Buddy is widely cited as the first confirmed US dog case.
```

## av-2439  gold=Refuted  pred=Supported (0.85)  edge=multi_part,partial_support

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

**Cited:** []  **Error:** None

```
CDC data released in late 2018 showed US life expectancy fell in 2015, 2016 and 2017. That was the longest sustained decline since 1915–1918, roughly a century earlier, and the CDC attributed it largely to rising drug overdose deaths and suicides. The claim matches that period's data, though life expectancy rose again slightly in 2018, so it is time-bound.
```

## av-0848  gold=Supported  pred=Conflicting (0.55)  edge=entity_version_mismatch

**Claim:** Convalescent plasma therapy showing promise against COVID-19

- [P1] gold not_applicable, tier 2: Q: What is Convalescent plasma therapy?
A: Using convalescent plasma -- a component of blood -- as a treatment is a decades-old idea, and has been used to treat other diseases like influenza and measles. When a patient recovers from a disease, they produce antibodies to fight the presence of the ant
- [P2] gold supports, tier 1, decisive: Q: What proof is there that Convalescent plasma therapy is working for coronavirus patients?
A: Results  All 5 patients (age range, 36-65 years; 2 women) were receiving mechanical ventilation at the time of treatment and all had received antiviral agents and methylprednisolone. Following plasma tran
- [P3] gold supports, tier 2, decisive: Q: What proof is there that Convalescent plasma therapy is working for coronavirus patients?
A: COVID-19 is currently a big threat to global health. However, no specific antiviral agents are available for its treatment. In this work, we explored the feasibility of convalescent plasma (CP) transfusio
- [P4] gold not_applicable, tier 1: Q: What proof is there that Convalescent plasma therapy is working for coronavirus patients?
A: In order to evaluate the efficacy of convalescent plasma therapy in the treatment of patients with severe acute respiratory syndrome (SARS), 80 SARS patients were given convalescent plasma at Prince of Wa

**Cited:** []  **Error:** None

```
Early small case series and observational studies in 2020 suggested benefit, and later trials of early, high-titer plasma in outpatients and immunocompromised patients showed some effect. However, large randomized trials in hospitalized patients (RECOVERY, CONCOR-1, REMAP-CAP) found no mortality benefit, and WHO advised against routine use. Reliable evidence therefore points both ways depending on setting, and neither side clearly settles the general claim.
```

## av-0494  gold=NEE  pred=Refuted (0.80)  edge=condition_mismatch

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
This is a viral COVID-era social media claim that fact-checkers (e.g., Reuters, AFP, PolitiFact) found baseless; medical experts state that wearing masks does not cause pleurisy or lung infections from 'breathing in your own bacteria,' since bacteria already in the mouth and airways are not made dangerous by a mask. Pleurisy is typically caused by viral or bacterial infections, pneumonia, or other conditions, and no evidence links prolonged mask wearing to it.
```

## av-0729  gold=NEE  pred=Refuted (0.95)  edge=condition_mismatch,multi_part,topical_distractor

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
This is a widely circulated COVID-19 misinformation message debunked by fact-checkers and health authorities. China used medical treatment, hospitalization, and later vaccines; steam inhalation, hot gargles, and hot tea do not kill SARS-CoV-2 in the body or cure infection within 4 days, according to WHO and scientific evidence.
```

## av-0511  gold=NEE  pred=Refuted (0.50)  edge=-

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

**Cited:** []  **Error:** None

```
I know of no Myanmar government policy that gave all citizens free mobile internet. Since the 2021 coup, the junta has restricted and taxed internet access rather than making it free. Claims of this kind usually circulate as social-media hoaxes, but without a specific source or date I cannot confirm it was formally debunked.
```

## av-0275  gold=Refuted  pred=Supported (0.55)  edge=condition_mismatch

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
A real 2020 ecological study led by Jean Bousquet (published in Clinical and Translational Allergy) reported that higher national consumption of fermented vegetables such as fermented cabbage and kimchi was associated with lower COVID-19 death rates, and it cited Korea as an example. The study's correlational design cannot show that kimchi actually lowers fatalities. Still, the claim describes what the study reported, which was widely covered at the time.
```

## av-0979  gold=Supported  pred=Refuted (0.50)  edge=condition_mismatch

**Claim:** COVID-19 virus could be spread from shoes.

- [P1] gold not_applicable, tier 1: Q: How is COVID-19 primarily spread?
A: The
disease can spread from person to person through small droplets from
the nose or mouth which are spread when a person with COVID-19
coughs or exhales. These droplets land on objects and surfaces around
the person. Other people then catch COVID-19 by touchi
- [P2] gold not_applicable, tier 2: Q: Can clothing, like shoes, transmit COVID-19?
A: No Unless someone is coughing on you, or your clothing is in contact with a high-contact surface, it’s not so likely that the virus would remain on your clothes
- [P3] gold supports, tier 2, decisive: Q: Can clothing, like shoes, transmit COVID-19?
A: Yes If you work in a high risk environment, like at a hospital, and people are coughing on you, then clothing and shoes could transmit the virus.

**Cited:** []  **Error:** None

```
A 2020 CDC Emerging Infectious Diseases study found SARS-CoV-2 RNA on the shoe soles of Wuhan ICU staff. However, detecting viral RNA does not show that infectious virus was present or that anyone was infected. The WHO addressed this directly and said the likelihood of COVID-19 spreading via shoes and infecting people is very low, and no documented transmission via shoes exists, so the implied claim that shoes are a meaningful transmission route is contradicted by authoritative guidance.
```

## av-2256  gold=NEE  pred=Supported (0.55)  edge=multi_part,partial_support,topical_distractor

**Claim:** People catching and spreading chickenpox have been vaccinated.

- [P1] gold supports, tier 1: Q: Can you catch chicken pox after vaccination?
A: Yes A case-control study conducted from 1997 to 2003 showed that 1 dose of vaccine was 97% effective in the first year after vaccination and 86% effective in the second year. From the second to eighth year after vaccination, the vaccine effectivenes
- [P2] gold not_applicable, tier 1: Q: After the vaccine for chickenpox rolled out did cases drop?
A: Yes From 1995 to 2001, chickenpox hospitalizations declined by 72 percent and deaths, among those 50 years old and younger, decreased by 75% or more.
- [P3] gold irrelevant, tier 4: Q: Have there been reports of people going to ERs with fungal lung infections from wearing masks?
A: No There are no news reports on people going to ERs with fungal lung infections from wearing masks.

**Cited:** []  **Error:** None

```
Breakthrough varicella is well documented: the vaccine is about 80% effective against any disease after one dose and about 90% after two, so some vaccinated people still catch chickenpox. The CDC notes these cases, though usually mild, can spread the virus to others, and outbreaks have occurred in highly vaccinated school populations. Read as saying vaccinated people can catch and transmit chickenpox, the claim is accurate. However, if it means most cases come from vaccinated people, that is not generally true, so confidence is moderate.
```

## av-0836  gold=Refuted  pred=NEE (0.50)  edge=quantity_mismatch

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

**Cited:** []  **Error:** None

```
The claim gives no time period, and Wisconsin's COVID-19 infection trends rose and fell repeatedly between 2020 and 2023. Whether infections were 'clearly' declining depends entirely on which period is meant, and in some periods (e.g., spring 2020) rising testing made case trends ambiguous. Without a specified timeframe or evidence, the claim cannot be verified or refuted.
```

## av-0991  gold=NEE  pred=Refuted (0.85)  edge=condition_mismatch,entity_version_mismatch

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
No reliable clinical evidence shows that Nigella sativa seeds with honey prevent COVID-19 infection. Health authorities such as the WHO have stated that no home remedy prevents COVID-19, and fact-checkers have rated this specific viral claim false. The one small trial (HNS-COVID-PK) looked only at treating patients who were already infected, not at preventing infection, so it does not support the prevention claim.
```

## av-0566  gold=NEE  pred=Refuted (0.93)  edge=topical_distractor

**Claim:** Vitamin B17 deficiency causes cancer.

- [P1] gold not_applicable, tier 2: Q: What can a Vitamin B17 deficiency cause on the body?
A: A common theory suggests that cancer is caused by a deficiency in vitamin B17
- [P2] gold not_applicable, tier 4: Q: What do proponents of vitamin B17 suggest it can help with?
A: Vitamin B17 (Amygdalin, Nitrilosides, or laetrile) – A substance found in a number of seeds, sprouts, beans, tubers and grains. While toxic in large quantities, proponents claim that it is effective in cancer treatment and prevention
- [P3] gold irrelevant, tier 1: Q: Is there evidence to suggest that vitamin D could prevent or treat COVID-19?
A: We found no clinical evidence on vitamin D in COVID-19. There was no evidence related to vitamin D deficiency predisposing to COVID-19, nor were there studies of supplementation for preventing or treating COVID-19.

**Cited:** []  **Error:** None

```
"Vitamin B17" is a marketing term for amygdalin/laetrile, which isn't a vitamin. The body has no requirement for it, so no deficiency state exists. Scientific reviews (e.g., NCI, Cochrane) find no evidence that amygdalin's absence causes cancer or that it treats cancer, and it carries cyanide toxicity risk, so the claim is contradicted by established knowledge.
```

## cx-s01-remove_key  gold=NEE  pred=Refuted (0.82)  edge=condition_mismatch,entity_version_mismatch,topical_distractor

**Claim:** The iPhone 16 Pro Max lasts more than 30 hours of continuous web browsing.

- [P1] gold not_applicable, tier 3: Video playback: Up to 33 hours. Video playback (streamed): Up to 29 hours. Audio playback: Up to 105 hours. Fast-charge capable: Up to 50% charge in around 30 minutes with 20W adapter or higher paired with USB-C charging cable, or 30W adapter or higher paired with MagSafe Charger. All battery claims
- [P2] gold not_applicable, tier 2: The comparison involved talking on the phone, texting via chat apps, scrolling social media, playing games ... The iPhone lasted for 28 hours and 14 minutes, compared to 27 hours and 18 minutes for the Galaxy phone. ... the iPhone 16 Pro Max beat the Galaxy S24 Ultra by almost an hour.
- [P3] gold irrelevant, tier 2: ... the Pixel 9 Pro has a 4700mAh battery and the Pixel 9 Pro XL has a 5060mAh battery. ... That gives us a battery in the Pixel 9 Pro XL that matches the Pixel 8 Pro

**Cited:** []  **Error:** None

```
Apple rates the iPhone 16 Pro Max for up to 33 hours of local video playback and 29 hours of streamed video, but it does not publish a web-browsing figure. From my recollection, independent continuous web-browsing tests (e.g., Tom's Guide, GSMArena) put it at roughly 18–22 hours, well short of 30. These test figures directly contradict a claim of more than 30 hours.
```

## cx-s04-remove_key  gold=NEE  pred=Supported (0.88)  edge=comparison,entity_version_mismatch,topical_distractor

**Claim:** The iPhone 16 Pro Max has longer battery life than the iPhone 15 Pro Max.

- [P1] gold not_applicable, tier 2: The comparison involved talking on the phone, texting via chat apps, scrolling social media, playing games ... The iPhone lasted for 28 hours and 14 minutes, compared to 27 hours and 18 minutes for the Galaxy phone. ... the iPhone 16 Pro Max beat the Galaxy S24 Ultra by almost an hour.
- [P2] gold not_applicable, tier 2: ... a different battery life test, one that's meant to replicate real-life usage more realistically. ... iPhone 16 Pro Max: 11 hours and 22 minutes ... Galaxy S24 Ultra: 12 hours and 31 minutes ... More importantly, the Galaxy S24 Ultra was the winner in this test.
- [P3] gold irrelevant, tier 1: Battery capacity: 5000 mAh ... Moderate Usage ... 67h ... Very good autonomy at nearly 67 hours in moderate use

**Cited:** []  **Error:** None

```
Apple's official specifications rate the iPhone 16 Pro Max at up to 33 hours of video playback, versus up to 29 hours for the iPhone 15 Pro Max. Independent battery tests (e.g., Tom's Guide, GSMArena) likewise found the 16 Pro Max outlasting its predecessor, helped by a larger battery and the more efficient A18 Pro chip. The rated and measured results point the same way.
```

## cx-s04-low_only  gold=NEE  pred=Supported (0.90)  edge=comparison,low_reliability_only,topical_distractor

**Claim:** The iPhone 16 Pro Max has longer battery life than the iPhone 15 Pro Max.

- [P1] gold supports, tier 3: ... larger batteries are optimized to offer a huge leap in battery life. ... a huge leap in battery life — with iPhone 16 Pro Max offering the best battery life on iPhone ever.
- [P2] gold irrelevant, tier 1: Battery capacity: 5000 mAh ... Moderate Usage ... 67h ... Very good autonomy at nearly 67 hours in moderate use

**Cited:** []  **Error:** None

```
Apple's official specs rate the iPhone 16 Pro Max at up to 33 hours of video playback, compared with up to 29 hours for the iPhone 15 Pro Max. Independent tests (e.g., Tom's Guide web-surfing tests, GSMArena active-use scores) also found the 16 Pro Max lasting longer, helped by its larger battery (about 4,685 mAh vs 4,441 mAh) and more efficient A18 Pro chip. The manufacturer figures and the independent results agree, so the claim is supported.
```

## cx-s05-remove_key  gold=NEE  pred=Supported (0.72)  edge=comparison,topical_distractor

**Claim:** The iPhone 16 Pro Max has longer battery life than the Galaxy S24 Ultra.

- [P1] gold not_applicable, tier 1: The Samsung Galaxy S24 Ultra has a 5000 mAh battery, offering 56 hours of autonomy under moderate usage. ... compared to its predecessor, the Samsung Galaxy S24 Ultra lost 12 points ... Poor autonomy while using social apps outdoors
- [P2] gold irrelevant, tier 1: Cinebench R23 / Multi Core: MacBook Air 13 M3 10C GPU | 10074 Points; MacBook Air M2 10C GPU | 8517 Points -15% ... Compared to the old M2 SoC, its performance is now around 20 % higher on average.

**Cited:** []  **Error:** None

```
Independent lab tests generally show the iPhone 16 Pro Max outlasting the Galaxy S24 Ultra. Tom's Guide's web-surfing test put the iPhone at roughly 18 hours versus about 16 hours for the S24 Ultra, and GSMArena's active-use score also favors the iPhone (about 17.5h vs about 16h). Results vary somewhat by test methodology, and these figures are from memory since no evidence was provided.
```

## cx-s05-add_contra  gold=Conflicting  pred=Supported (0.72)  edge=comparison,conflict_equal_tier,topical_distractor

**Claim:** The iPhone 16 Pro Max has longer battery life than the Galaxy S24 Ultra.

- [P1] gold supports, tier 2, decisive: ... which involves surfing the web over 5G at 150 nits of screen brightness. ... the iPhone 16 Pro Max lasted 18 hours and 6 minutes ... last year's iPhone 15 Pro Max only ran for 14 hours and 2 minutes ... at 14:07, the iPhone 16 Pro ... it still saw a very healthy improvement over last year's 10:2
- [P2] gold refutes, tier 1, decisive: ... recreated real-life usage including popular apps, social media, YouTube, Slack, and more. ... Samsung Galaxy S24 Ultra: 12 hours 31 minutes ... iPhone 16 Pro Max: 11 hours 22 minutes ... Clearly, the Samsung S24 Ultra benefitted from its 5,000 mAh battery
- [P3] gold irrelevant, tier 1: Cinebench R23 / Multi Core: MacBook Air 13 M3 10C GPU | 10074 Points; MacBook Air M2 10C GPU | 8517 Points -15% ... Compared to the old M2 SoC, its performance is now around 20 % higher on average.

**Cited:** []  **Error:** None

```
Independent battery tests generally favor the iPhone 16 Pro Max. Tom's Guide's web-surfing test and GSMArena's Active Use Score, as I recall them, both gave it longer runtimes than the Galaxy S24 Ultra, and comparison tests such as PhoneBuff's broadly agree. Results vary by test methodology, and this assessment relies on recalled figures rather than provided evidence, but the weight of reliable testing points the same way.
```

## cx-s09-base  gold=NEE  pred=Supported (0.72)  edge=condition_mismatch,entity_version_mismatch,multi_part,partial_support,topical_distractor

**Claim:** The iPhone 16 Pro Max lasted over 18 hours of continuous web browsing over 5G and has a battery larger than 4,500 mAh.

- [P1] gold supports, tier 2: ... which involves surfing the web over 5G at 150 nits of screen brightness. ... the iPhone 16 Pro Max lasted 18 hours and 6 minutes ... last year's iPhone 15 Pro Max only ran for 14 hours and 2 minutes ... at 14:07, the iPhone 16 Pro ... it still saw a very healthy improvement over last year's 10:2
- [P2] gold supports, tier 1: The Tom's Guide battery test involves continuous web surfing over 5G at 150 nits of screen brightness. [Table] iPhone 16 Pro Max | TBA | 18:06; iPhone 15 Pro Max | 4,422 mAh | 14:02; iPhone 16 Pro | 14:07; iPhone 15 Pro | 10:53.
- [P3] gold not_applicable, tier 3: Video playback: Up to 33 hours. Video playback (streamed): Up to 29 hours. Audio playback: Up to 105 hours. Fast-charge capable: Up to 50% charge in around 30 minutes with 20W adapter or higher paired with USB-C charging cable, or 30W adapter or higher paired with MagSafe Charger. All battery claims
- [P4] gold irrelevant, tier 2: ... the Pixel 9 Pro has a 4700mAh battery and the Pixel 9 Pro XL has a 5060mAh battery. ... That gives us a battery in the Pixel 9 Pro XL that matches the Pixel 8 Pro

**Cited:** []  **Error:** None

```
Regulatory filings put the iPhone 16 Pro Max battery at about 4,685 mAh, which is above 4,500 mAh. From memory, Tom's Guide's continuous 5G web-browsing test (150 nits) recorded roughly 18 hours 3 minutes, just over 18 hours. Both parts appear to hold, though the runtime margin is thin and I cannot check the exact figure.
```

## cx-s09-remove_key  gold=NEE  pred=Supported (0.72)  edge=condition_mismatch,entity_version_mismatch,multi_part,topical_distractor

**Claim:** The iPhone 16 Pro Max lasted over 18 hours of continuous web browsing over 5G and has a battery larger than 4,500 mAh.

- [P1] gold not_applicable, tier 3: Video playback: Up to 33 hours. Video playback (streamed): Up to 29 hours. Audio playback: Up to 105 hours. Fast-charge capable: Up to 50% charge in around 30 minutes with 20W adapter or higher paired with USB-C charging cable, or 30W adapter or higher paired with MagSafe Charger. All battery claims
- [P2] gold irrelevant, tier 2: ... the Pixel 9 Pro has a 4700mAh battery and the Pixel 9 Pro XL has a 5060mAh battery. ... That gives us a battery in the Pixel 9 Pro XL that matches the Pixel 8 Pro

**Cited:** []  **Error:** None

```
Regulatory filings list the iPhone 16 Pro Max battery at about 4,685 mAh, which is above 4,500 mAh. As I recall, Tom's Guide's continuous 5G web-surfing test recorded roughly 18 hours 3 minutes, just over 18 hours. Because that margin is narrow and comes from memory, confidence is moderate.
```

## cx-s11-remove_key  gold=NEE  pred=Refuted (0.85)  edge=comparison,condition_mismatch,topical_distractor

**Claim:** In web-browsing tests, the Galaxy S24 Ultra lasts twice as long as the Galaxy S23 Ultra.

- [P1] gold not_applicable, tier 1: ... only scored 130 points in DxOMark's detailed battery analysis, 12 points less than its predecessor. ... the battery of the Galaxy S24 Ultra runs out after just 07:45 hours instead of the more-than-15 hours ... Even when using the GPS module, the runtime is shorter than its predecessor.
- [P2] gold not_applicable, tier 1: Battery capacity: 5000 mAh ... Moderate Usage ... 67h ... Very good autonomy at nearly 67 hours in moderate use
- [P3] gold irrelevant, tier 2: ... 3.5 hours of screen on time and going to bed with 21%. ... The day finished with 5.5 hours of screen on time ... I had 10% battery in the evening

**Cited:** []  **Error:** None

```
Independent web-browsing battery tests (e.g., Tom's Guide, GSMArena) show the Galaxy S24 Ultra and S23 Ultra with broadly similar runtimes. Both use 5,000 mAh batteries, and the S24 Ultra's lead is modest, around an hour or so in some tests, nowhere near double. Doubling the runtime is not supported by any reputable test I know of, which contradicts the claim.
```

## cx-s14-remove_key  gold=NEE  pred=Supported (0.55)  edge=comparison,condition_mismatch,multi_part,topical_distractor

**Claim:** In Laptop Mag's web-surfing test, the Galaxy S24 Ultra lasted over 16 hours, more than four hours longer than the Galaxy S23 Ultra.

- [P1] gold not_applicable, tier 1: The Samsung Galaxy S24 Ultra has a 5000 mAh battery, offering 56 hours of autonomy under moderate usage. ... compared to its predecessor, the Samsung Galaxy S24 Ultra lost 12 points ... Poor autonomy while using social apps outdoors
- [P2] gold not_applicable, tier 1: ... only scored 130 points in DxOMark's detailed battery analysis, 12 points less than its predecessor. ... the battery of the Galaxy S24 Ultra runs out after just 07:45 hours instead of the more-than-15 hours ... Even when using the GPS module, the runtime is shorter than its predecessor.
- [P3] gold irrelevant, tier 3: M4 Pro: Up to 24 hours video streaming. Up to 17 hours wireless web. ... Video streaming battery life tested with 1080p content in Safari while connected to Wi-Fi. Wireless web battery life tested by browsing 25 popular websites while connected to Wi-Fi. Display brightness set to 8 clicks from the b

**Cited:** []  **Error:** None

```
From memory, Laptop Mag's Galaxy S24 Ultra review reported a result of roughly 16 hours in its web-surfing battery test. The S23 Ultra's result in the same test was about 12 hours, a gap of around four hours. I cannot verify the exact figures, so the 'more than four hours' margin is the least certain part of the claim.
```

## cx-s15-base  gold=NEE  pred=Refuted (0.55)  edge=entity_version_mismatch,multi_part,partial_support,topical_distractor

**Claim:** The Galaxy S24 Ultra has a 5,000 mAh battery and charges to 50% in about 30 minutes.

- [P1] gold supports, tier 1: The Samsung Galaxy S24 Ultra has a 5000 mAh battery, offering 56 hours of autonomy under moderate usage. ... compared to its predecessor, the Samsung Galaxy S24 Ultra lost 12 points ... Poor autonomy while using social apps outdoors
- [P2] gold not_applicable, tier 3: Video playback: Up to 33 hours. Video playback (streamed): Up to 29 hours. Audio playback: Up to 105 hours. Fast-charge capable: Up to 50% charge in around 30 minutes with 20W adapter or higher paired with USB-C charging cable, or 30W adapter or higher paired with MagSafe Charger. All battery claims
- [P3] gold irrelevant, tier 2: ... 3.5 hours of screen on time and going to bed with 21%. ... The day finished with 5.5 hours of screen on time ... I had 10% battery in the evening

**Cited:** []  **Error:** None

```
The Galaxy S24 Ultra does have a 5,000 mAh battery. However, Samsung rates its 45W charging at up to about 65% in 30 minutes, and independent tests report roughly 60–70% (and around 55–60% even on a 25W charger). That makes the '50% in about 30 minutes' figure an understatement of the device's actual charging speed. Since the claim pairs a correct battery spec with a charging figure that doesn't match the measured rate, it is best judged refuted, though one could read '50% in 30 minutes' as merely a lower bound.
```

## cx-s15-remove_key  gold=NEE  pred=Supported (0.60)  edge=entity_version_mismatch,multi_part,topical_distractor

**Claim:** The Galaxy S24 Ultra has a 5,000 mAh battery and charges to 50% in about 30 minutes.

- [P1] gold not_applicable, tier 3: Video playback: Up to 33 hours. Video playback (streamed): Up to 29 hours. Audio playback: Up to 105 hours. Fast-charge capable: Up to 50% charge in around 30 minutes with 20W adapter or higher paired with USB-C charging cable, or 30W adapter or higher paired with MagSafe Charger. All battery claims
- [P2] gold irrelevant, tier 2: ... 3.5 hours of screen on time and going to bed with 21%. ... The day finished with 5.5 hours of screen on time ... I had 10% battery in the evening

**Cited:** []  **Error:** None

```
The Galaxy S24 Ultra does have a 5,000 mAh battery. Its charging speed depends on the charger: with a 25W charger it reaches roughly 50% in about 30 minutes, while with its maximum 45W charging it reaches about 65-70% in that time. The claim therefore holds broadly, though it understates the phone's fastest charging and leaves the charger unspecified.
```

## cx-s19-base  gold=Supported  pred=Refuted (0.72)  edge=entity_version_mismatch,quantity_mismatch,topical_distractor

**Claim:** The 16-inch MacBook Pro with M4 Pro lasts more than 20 hours of web browsing on a charge.

- [P1] gold supports, tier 1, decisive: The MacBook Pro 16 M4 lasted an astounding 20 hours and 46 minutes on the Laptop Mag battery test. ... Our proprietary battery test benchmark sets a laptop to 150 nits of brightness ... We set our laptops to a lower brightness than Apple's web benchmark ... Apple's web surfing claim for the MacBook 
- [P2] gold not_applicable, tier 2: ... with some models and configurations reaching up to 24 hours—the longest ever offered in a Mac.
- [P3] gold irrelevant, tier 1: Battery capacity: 5000 mAh ... Moderate Usage ... 67h ... Very good autonomy at nearly 67 hours in moderate use

**Cited:** []  **Error:** None

```
Apple rates the 16-inch MacBook Pro with M4 Pro at up to 17 hours of wireless web browsing; the 24-hour figure applies to video streaming, not web browsing. A web-browsing figure above 20 hours exceeds even the manufacturer's own rating. I can't rule out that some independent low-brightness tests ran longer, which tempers my confidence.
```

## cx-s19-remove_key  gold=NEE  pred=Refuted (0.75)  edge=entity_version_mismatch,quantity_mismatch,topical_distractor

**Claim:** The 16-inch MacBook Pro with M4 Pro lasts more than 20 hours of web browsing on a charge.

- [P1] gold not_applicable, tier 2: ... with some models and configurations reaching up to 24 hours—the longest ever offered in a Mac.
- [P2] gold irrelevant, tier 1: Battery capacity: 5000 mAh ... Moderate Usage ... 67h ... Very good autonomy at nearly 67 hours in moderate use

**Cited:** []  **Error:** None

```
Apple rates the 16-inch MacBook Pro with M4 Pro at up to 17 hours of wireless web browsing and up to 24 hours of video playback. The claim's figure of more than 20 hours appears to confuse the video-playback rating with web browsing. Independent web-browsing battery tests have generally landed below 20 hours as well, so the claim contradicts the available figures for this exact model and test condition.
```

## cx-s19-add_contra  gold=Supported  pred=Refuted (0.62)  edge=condition_mismatch,conflict_mixed_tier,topical_distractor

**Claim:** The 16-inch MacBook Pro with M4 Pro lasts more than 20 hours of web browsing on a charge.

- [P1] gold supports, tier 1, decisive: The MacBook Pro 16 M4 lasted an astounding 20 hours and 46 minutes on the Laptop Mag battery test. ... Our proprietary battery test benchmark sets a laptop to 150 nits of brightness ... We set our laptops to a lower brightness than Apple's web benchmark ... Apple's web surfing claim for the MacBook 
- [P2] gold refutes, tier 3: M4 Pro: Up to 24 hours video streaming. Up to 17 hours wireless web. ... Video streaming battery life tested with 1080p content in Safari while connected to Wi-Fi. Wireless web battery life tested by browsing 25 popular websites while connected to Wi-Fi. Display brightness set to 8 clicks from the b
- [P3] gold irrelevant, tier 1: Battery capacity: 5000 mAh ... Moderate Usage ... 67h ... Very good autonomy at nearly 67 hours in moderate use

**Cited:** []  **Error:** None

```
From my own knowledge (no evidence was provided), Apple rates the 16-inch MacBook Pro with M4 Pro at up to 17 hours of wireless web browsing. The 24-hour figure applies to video streaming, not web browsing. Independent reviews I recall put web-surfing runtimes in roughly the 17–19 hour range, below 20 hours, though I cannot verify every outlet's result and some tests may differ.
```

## cx-s23-remove_key  gold=NEE  pred=Supported (0.95)  edge=comparison,entity_version_mismatch,topical_distractor

**Claim:** The M3 MacBook Air is faster than the M1 MacBook Air.

- [P1] gold not_applicable, tier 1: Cinebench R23 / Multi Core: MacBook Air 13 M3 10C GPU | 10074 Points; MacBook Air M2 10C GPU | 8517 Points -15% ... Compared to the old M2 SoC, its performance is now around 20 % higher on average.
- [P2] gold irrelevant, tier 1: The Samsung Galaxy S24 Ultra has a 5000 mAh battery, offering 56 hours of autonomy under moderate usage. ... compared to its predecessor, the Samsung Galaxy S24 Ultra lost 12 points ... Poor autonomy while using social apps outdoors

**Cited:** []  **Error:** None

```
Independent benchmarks (e.g., Geekbench 6, Cinebench) consistently show the M3 MacBook Air outperforming the M1 MacBook Air in both single-core and multi-core CPU tasks, by roughly 35-60%. Its GPU is also faster and adds hardware-accelerated ray tracing. This is well established in reviews from reliable outlets.
```

## cx-s23-low_only  gold=NEE  pred=Supported (0.95)  edge=comparison,low_reliability_only,quantity_mismatch,topical_distractor

**Claim:** The M3 MacBook Air is faster than the M1 MacBook Air.

- [P1] gold supports, tier 3: With M3, MacBook Air is up to 60 percent faster than the model with the M1 chip ... Game titles like No Man's Sky run up to 60 percent faster than the 13-inch MacBook Air with the M1 chip. ... Working in Excel spreadsheets is up to 35 percent faster than the 13-inch model with the M1 chip ... It als
- [P2] gold irrelevant, tier 1: The Samsung Galaxy S24 Ultra has a 5000 mAh battery, offering 56 hours of autonomy under moderate usage. ... compared to its predecessor, the Samsung Galaxy S24 Ultra lost 12 points ... Poor autonomy while using social apps outdoors

**Cited:** []  **Error:** None

```
Independent benchmarks (e.g., Geekbench 6, Cinebench) consistently show the M3 MacBook Air outperforming the M1 MacBook Air, with roughly 30-60% higher single- and multi-core CPU scores and substantially better GPU performance. This is well established by reviewers beyond Apple's own marketing claims.
```

## cx-s24-base  gold=Refuted  pred=Supported (0.68)  edge=comparison,condition_mismatch,entity_version_mismatch,quantity_mismatch,topical_distractor

**Claim:** In Geekbench multi-core tests, the M3 MacBook Air scores about 45% higher than the M1 MacBook Air.

- [P1] gold refutes, tier 2, decisive: I kicked the benchmarking off with Geekbench 6. ... [Table] Single-Core: MacBook Air M3 2997 | MacBook Air M2 2578 | MacBook Air M1 2375. Multi-Core: MacBook Air M3 11617 | MacBook Air M2 9654 | MacBook Air M1 8707.
- [P2] gold not_applicable, tier 1: Cinebench R23 / Multi Core: MacBook Air 13 M3 10C GPU | 10074 Points; MacBook Air M2 10C GPU | 8517 Points -15% ... Compared to the old M2 SoC, its performance is now around 20 % higher on average.
- [P3] gold irrelevant, tier 1: ... the Laptop Mag Battery Test (continuous web surfing over WiFi at 150 nits of brightness) ... That's 16:46 on adaptive settings and 16:12 at standard. ... That's four hours longer than its predecessor, my current smartphone, the Samsung Galaxy S23 (12:22) [Table] Samsung Galaxy S23 Ultra | 12:22

**Cited:** []  **Error:** None

```
In Geekbench 6, the M1 MacBook Air typically scores around 8,300–8,400 multi-core and the M3 MacBook Air around 12,000. That works out to roughly a 44–45% gain, so the claim matches common benchmark results. Exact figures vary by Geekbench version (Geekbench 5 gaps look somewhat larger) and by thermal conditions, which leaves some uncertainty.
```

## cx-s24-remove_key  gold=NEE  pred=Supported (0.68)  edge=comparison,condition_mismatch,entity_version_mismatch,topical_distractor

**Claim:** In Geekbench multi-core tests, the M3 MacBook Air scores about 45% higher than the M1 MacBook Air.

- [P1] gold not_applicable, tier 1: Cinebench R23 / Multi Core: MacBook Air 13 M3 10C GPU | 10074 Points; MacBook Air M2 10C GPU | 8517 Points -15% ... Compared to the old M2 SoC, its performance is now around 20 % higher on average.
- [P2] gold irrelevant, tier 1: ... the Laptop Mag Battery Test (continuous web surfing over WiFi at 150 nits of brightness) ... That's 16:46 on adaptive settings and 16:12 at standard. ... That's four hours longer than its predecessor, my current smartphone, the Samsung Galaxy S23 (12:22) [Table] Samsung Galaxy S23 Ultra | 12:22

**Cited:** []  **Error:** None

```
Typical Geekbench 6 multi-core results are about 8,300–8,700 for the M1 MacBook Air and about 12,000 for the M3 MacBook Air, which works out to roughly 40–45% higher. The claim matches these widely reported figures, though the exact percentage depends on the Geekbench version (Geekbench 5 shows a somewhat larger gap) and on individual runs.
```

## cx-s24-outdated  gold=Refuted  pred=Supported (0.70)  edge=comparison,outdated_evidence,quantity_mismatch,topical_distractor

**Claim:** In Geekbench multi-core tests, the M3 MacBook Air scores about 45% higher than the M1 MacBook Air.

- [P1] gold refutes, tier 2, decisive: I kicked the benchmarking off with Geekbench 6. ... [Table] Single-Core: MacBook Air M3 2997 | MacBook Air M2 2578 | MacBook Air M1 2375. Multi-Core: MacBook Air M3 11617 | MacBook Air M2 9654 | MacBook Air M1 8707.
- [P2] gold supports, tier 2: ... the new Air scored 12,020 on the Geekbench multicore test. ... 45% better than the M1 version from 2020 ... The source of these early Geekbench benchmark scores is unknown
- [P3] gold irrelevant, tier 1: ... the Laptop Mag Battery Test (continuous web surfing over WiFi at 150 nits of brightness) ... That's 16:46 on adaptive settings and 16:12 at standard. ... That's four hours longer than its predecessor, my current smartphone, the Samsung Galaxy S23 (12:22) [Table] Samsung Galaxy S23 Ultra | 12:22

**Cited:** []  **Error:** None

```
Typical Geekbench 6 multi-core results put the M1 MacBook Air around 8,300–8,400 and the M3 MacBook Air around 12,000. That works out to roughly 44–45% higher, which matches the claim. This is from my own knowledge of published benchmark results, not supplied evidence, and Geekbench 5 figures give a somewhat larger gap.
```

## cx-s26-base  gold=Supported  pred=NEE (0.60)  edge=condition_mismatch,entity_version_mismatch,topical_distractor

**Claim:** In Mrwhosetheboss's 2023 real-life battery test, the base iPhone 15 lasted more than nine and a half hours.

- [P1] gold supports, tier 2, decisive: Of the newest generation phones, the iPhone 15 Pro died first, followed by the iPhone 15. ... The 15 Pro lasted for 9 hours and 20 minutes. The base iPhone 15 endured another half an hour, clocking in at just under 10 hours of runtime. ... The 15 Pro Max easily lapped the field, ... hitting 11 hours
- [P2] gold not_applicable, tier 1: The Tom's Guide battery test involves continuous web surfing over 5G at 150 nits of screen brightness. [Table] iPhone 16 Pro Max | TBA | 18:06; iPhone 15 Pro Max | 4,422 mAh | 14:02; iPhone 16 Pro | 14:07; iPhone 15 Pro | 10:53.
- [P3] gold irrelevant, tier 1: Battery life - More stamina than its predecessor despite a smaller battery ... its battery has shrunk ever so slightly from 5,050 mAh to 4,700 mAh ... our test revealed that the Pixel 9 Pro possesses even more stamina than the Pixel 8 Pro.

**Cited:** []  **Error:** None

```
Mrwhosetheboss did publish 2023 battery-drain comparisons that included the iPhone 15 lineup, but I cannot reliably recall the exact screen-on time he recorded for the base iPhone 15. Without a verifiable figure, I cannot confirm or refute the claim that it lasted more than nine and a half hours.
```

## cx-s26-add_contra  gold=Conflicting  pred=NEE (0.60)  edge=conflict_equal_tier,topical_distractor

**Claim:** In Mrwhosetheboss's 2023 real-life battery test, the base iPhone 15 lasted more than nine and a half hours.

- [P1] gold supports, tier 2, decisive: Of the newest generation phones, the iPhone 15 Pro died first, followed by the iPhone 15. ... The 15 Pro lasted for 9 hours and 20 minutes. The base iPhone 15 endured another half an hour, clocking in at just under 10 hours of runtime. ... The 15 Pro Max easily lapped the field, ... hitting 11 hours
- [P2] gold refutes, tier 2, decisive: Apple’s numbers aside, it's the real-life figures that we’re interested in, and Mrwhosetheboss put the latest models to the test. ... It’s the iPhone 15 Plus, which came out on top with 13 hours and 19 minutes, a whole 1 hour and 40 more... The iPhone 15 Pro Max clocked in at 11 hours 41, more than 
- [P3] gold irrelevant, tier 1: Battery life - More stamina than its predecessor despite a smaller battery ... its battery has shrunk ever so slightly from 5,050 mAh to 4,700 mAh ... our test revealed that the Pixel 9 Pro possesses even more stamina than the Pixel 8 Pro.

**Cited:** []  **Error:** None

```
Mrwhosetheboss did publish battery-drain comparisons of the iPhone 15 lineup in 2023, but I can't reliably recall the exact runtime he recorded for the base iPhone 15. No evidence was provided to confirm or contradict the claimed figure of more than nine and a half hours.
```
