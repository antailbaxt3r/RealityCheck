# Errors: B0

## av-0702  gold=Supported  pred=Refuted (0.85)  edge=topical_distractor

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

## av-1162  gold=Supported  pred=Refuted (0.82)  edge=multi_part,partial_support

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

## av-1424  gold=Supported  pred=NEE (0.55)  edge=entity_version_mismatch,low_reliability_only,multi_part,partial_support,topical_distractor

**Claim:** Hong Kong uses AI technology using facial recognition to identify protesters if they so much as do anything on the street, so they can follow up with them and detain them later.

- [P1] gold not_applicable, tier 2: Q: Does Hong Kong use facial recognition in public places?
A: Yes Facial recognition is a key part of China’s drive to become a world leader in AI technology by 2030,
- [P2] gold supports, tier 4: Q: Does Hong Kong use facial recognition to identify and prosecute protestors?
A: Hong Kong authorities have implemented tracking methods in an attempt to curtail civil unrest by tracking protestors via facial recognition cameras and their cell phones.
- [P3] gold irrelevant, tier 1: Q: Can you hold your breath for 10 seconds if you have Covid-19?
A: It is possible to have no symptoms but still be positive for Covid-19. Therefore if a person could hold their breath for ten seconds before contracting covid 19, it is possible that they would still be able to do so even with Covid 

**Cited:** []  **Error:** None

```
During the 2019 protests, demonstrators widely feared that facial-recognition surveillance, including the 'smart lampposts', was being used to identify them, and they wore masks and tore down lampposts as a result. However, the Hong Kong government said the lampposts had no facial-recognition function, and there was no reliable public confirmation that police used AI facial recognition to systematically identify street protesters for later arrest. No direct evidence clearly proves or disproves the claim as stated.
```

## av-0275  gold=Conflicting  pred=Supported (0.55)  edge=condition_mismatch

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

## av-0979  gold=Conflicting  pred=Refuted (0.50)  edge=condition_mismatch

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

## av-2256  gold=Conflicting  pred=Supported (0.55)  edge=multi_part,partial_support,topical_distractor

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

## av-0358  gold=Conflicting  pred=Refuted (0.72)  edge=entity_version_mismatch

**Claim:** The US Centers for Disease Control and Prevention has said that bubonic plague can be spread through cough droplets.

- [P1] gold not_applicable, tier 1: Q: What information about the spread of the bubonic plague has the US Centers for Disease Control and Prevention (CDC) released?
A: The bite of an infected flea causes the infection to spread.
- [P2] gold not_applicable, tier 1: Q: If left untreated, can the bubonic plague form into another disease?
A: Yes The pneumonic plague is another form of the disease which can develop from untreated bubonic plague.
- [P3] gold refutes, tier 1, decisive: Q: How does the pneumonic plague spread?
A: Pneumonic plague may develop from inhaling infectious droplets or may develop from untreated bubonic or septicemic plague after the bacteria spread to the lungs. The pneumonia may cause respiratory failure and shock. Pneumonic plague is the most serious fo

**Cited:** []  **Error:** None

```
The CDC says plague spreads mainly through infected flea bites and contact with infected tissue or fluids. It attributes transmission by respiratory or cough droplets specifically to pneumonic plague (plague pneumonia), describing it as the only form spread person to person this way. The CDC does not say bubonic plague itself spreads through cough droplets, though untreated bubonic plague can progress to the pneumonic form.
```

## av-3522  gold=Conflicting  pred=Refuted (0.90)  edge=condition_mismatch,topical_distractor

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

**Cited:** []  **Error:** None

```
Studies measuring blood oxygen saturation in people wearing surgical or cloth masks find no clinically significant drop in oxygen levels. This holds for healthy adults, for older adults, and for people with COPD at rest and during exercise. Health authorities such as the WHO and CDC, and peer-reviewed research, state directly that properly worn masks do not cause hypoxia, which contradicts the claim.
```

## av-0836  gold=Conflicting  pred=NEE (0.50)  edge=quantity_mismatch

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

## av-0991  gold=Conflicting  pred=Refuted (0.85)  edge=condition_mismatch,entity_version_mismatch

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

## av-1256  gold=Conflicting  pred=Supported (0.85)  edge=comparison

**Claim:** The USA has succeeded in reducing greenhouse emissions in previous years.

- [P1] gold supports, tier 1, decisive: Q: When did greenhouse gas emissions drop in the USA?
A: In 2017, total gross U.S. greenhouse gas emissions were 6,472.3 MMT, or million metric tons, carbon dioxide (CO2) Eq.
- [P2] gold supports, tier 1, decisive: Q: What were the total gross U.S. greenhouse gas emissions in 2007?
A: In 2007, total gross U.S. greenhouse gas emissions were 7,371 MMT.
- [P3] gold not_applicable, tier 2: Q: Did the total gross U.S. greenhouse gas emissions rise after 2017?
A: Yes After three years of decline, US carbon dioxide (CO2) emissions rose sharply last year. Based on preliminary power generation, natural gas, and oil consumption data, we estimate emissions increased by 3.4% in 2018.

**Cited:** []  **Error:** None

```
According to EPA inventories and independent analyses such as Rhodium Group's, US greenhouse gas emissions peaked around 2005–2007 and have since fallen by roughly 15–17% as of 2023. The main drivers were the shift from coal to natural gas and renewables in electricity generation. Although emissions have fluctuated year to year (for example, rebounding after 2020), the overall trend shows the US has reduced emissions in previous years.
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

**Cited:** []  **Error:** None

```
Beta-propiolactone is used in making some vaccines (e.g., certain rabies and influenza vaccines) to inactivate viruses, but it hydrolyzes into non-toxic breakdown products during manufacturing, so no meaningful amount remains in the final vaccine. It is classified only as a possible or reasonably anticipated human carcinogen, based mainly on animal studies, not as a known human carcinogen at vaccine-relevant exposures. The claim presents a manufacturing reagent as a toxic vaccine ingredient, which fact-checkers have rated false or misleading.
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
