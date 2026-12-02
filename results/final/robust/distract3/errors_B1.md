# Errors: B1

## av-0105  gold=NEE  pred=Supported (0.80)  edge=comparison,low_reliability_only,multi_part,topical_distractor

**Claim:** Sweden, despite never having had lockdown, has a lower COVID-19 death rate than Spain, Italy, and the United Kingdom.

- [P1] gold not_applicable, tier 4: Q: What was the death rate in Sweden as a result of COVID-19?
A: 56.66 deaths per 100,000 inhabitants.
- [P2] gold irrelevant, tier 1: Q: Have there been confirmed cases of COVID-19 in children?
A: Yes There has been confirmed cases of COVID-19 in children.
- [P3] gold irrelevant, tier 2: Q: How many people have died as a result of COVID-19 in the United States as of 13 March 2020?
A: 43
- [P4] gold not_applicable, tier 4: Q: What was the death rate in Spain as a result of COVID-19?
A: 61.17 deaths per 100,000 inhabitants.
- [P5] gold supports, tier 4: Q: Which countries in the E.U. plus Switzerland, Norway, and the U.K. had a localized or national lockdown?
A: Belgium, U.K.,Spain, Italy, France, Ireland, Netherlands, Switzerland, Luxembourg, Portugal, Romania, Germany, Denmark, Austria, Bulgaria, Hungery, Slovenia, Finland, Norway, Estonia, Polan
- [P6] gold not_applicable, tier 4: Q: What was the death rate in Italy as a result of COVID-19?
A: 58.27 deaths per 100,000 inhabitants.
- [P7] gold not_applicable, tier 4: Q: What was the death rate in the U.K. as a result of COVID-19?
A: 70.10 deaths per 100,000 inhabitants.
- [P8] gold irrelevant, tier 4: Q: How many deaths has there been from Covid-19 in United States?
A: 572,200

**Cited:** ['P1', 'P4', 'P6', 'P7', 'P5']  **Error:** None

```
P1, P4, P6 and P7 all come from the same archived source and give death rates per 100,000 of 56.66 for Sweden, 61.17 for Spain, 58.27 for Italy and 70.10 for the UK, so Sweden's rate is lower than each of the three. P5 lists Spain, Italy and the UK among countries with lockdowns and leaves Sweden off the list, which fits the claim that Sweden never locked down. Together these passages verify the claim, though the snapshot date is not stated.
```

## av-0622  gold=NEE  pred=Supported (0.72)  edge=multi_part,partial_support,topical_distractor

**Claim:** A German Shephard dog in New York state, USA was the first domesticated dog in the United States to test positive for Covid-19 infection.

- [P1] gold supports, tier 2: Q: Did a dog test positive for COVID-19?
A: Yes The Department of Agriculture’s (USDA) National Veterinary Services Laboratories confirmed earlier this week that a case of COVID-19 has infected a German shepherd in New York.

The dog was tested after it displayed signs of a respiratory infection. Ad
- [P2] gold irrelevant, tier 2: Q: What percentage of world's Covid-19 cases are from USA?
A: about 25%
- [P3] gold not_applicable, tier 2: Q: Can animals catch COVID-19?
A: Yes Recent reports of SARS-CoV-2 infecting creatures such as monkeys, dogs, ferrets, domestic cats and even a tiger have raised the possibility that the pathogen could plague other species—including, perhaps, ones already imperiled by other, non-infectious threats.
- [P4] gold irrelevant, tier 4: Q: How many deaths has there been from Covid-19 in United States?
A: 572,200
- [P5] gold irrelevant, tier 2: Q: How many people have died as a result of COVID-19 in the United States as of 13 March 2020?
A: 43
- [P6] gold irrelevant, tier 1: Q: What Is COVID-19?
A: COVID-19 is a new strain of coronavirus

**Cited:** ['P1']  **Error:** None

```
P1 (BuzzFeed News, with a URL indicating 'coronavirus-dog-us-first') reports that the USDA's National Veterinary Services Laboratories confirmed COVID-19 in a German shepherd in New York, which matches the core of the claim. The URL slug points to this being the first U.S. dog case, though the passage text itself does not explicitly say 'first'. P3 confirms only that dogs can be infected, and the other passages are off-topic.
```

## av-2439  gold=Refuted  pred=Supported (0.60)  edge=multi_part,partial_support,topical_distractor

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

**Cited:** ['P1', 'P5', 'P4']  **Error:** None

```
P1 says this was the first three-year stretch of declining life expectancy since the 1918 flu pandemic a century ago, which matches the 'three years in a row, first time in 100 years' part of the claim. P5 says a CDC report named drug overdoses and suicides as causes of the decline, though it adds chronic liver disease as a third cause. P4's revised figures complicate this: they show 2016 flat with 2015 (78.7), so not every year strictly declined. Even so, the CDC framing in P1 and P5 broadly supports the claim.
```

## av-1424  gold=NEE  pred=Supported (0.60)  edge=entity_version_mismatch,low_reliability_only,multi_part,partial_support,topical_distractor

**Claim:** Hong Kong uses AI technology using facial recognition to identify protesters if they so much as do anything on the street, so they can follow up with them and detain them later.

- [P1] gold irrelevant, tier 2: Q: Was there anything in the experiment which may have affected the end result?
A: "I think the floors were so clean, from a microbiological point of view, because floors are dry, and most pathogens like salmonella, listeria, or E. coli can't survive without moisture." Agle Said.
- [P2] gold supports, tier 4: Q: Does Hong Kong use facial recognition to identify and prosecute protestors?
A: Hong Kong authorities have implemented tracking methods in an attempt to curtail civil unrest by tracking protestors via facial recognition cameras and their cell phones.
- [P3] gold not_applicable, tier 2: Q: Does Hong Kong use facial recognition in public places?
A: Yes Facial recognition is a key part of China’s drive to become a world leader in AI technology by 2030,
- [P4] gold irrelevant, tier 1: Q: Can steroids cure Covid-19?
A: Dexamethasone is a corticosteroid that can help reduce the length of time on a ventilator and save lives of patients with severe and critical illness. Steroids can help treat the symptoms of Covid-19 but they do not cure it.
- [P5] gold irrelevant, tier 1: Q: Can Anti-biotics cure Covid-19?
A: Antibiotics do not work against viruses; they only work on bacterial infections. COVID-19 is caused by a virus, so antibiotics do not work. Antibiotics should not be used as a means of prevention or treatment of COVID-19.

In hospitals, physicians will sometimes
- [P6] gold irrelevant, tier 1: Q: Can you hold your breath for 10 seconds if you have Covid-19?
A: It is possible to have no symptoms but still be positive for Covid-19. Therefore if a person could hold their breath for ten seconds before contracting covid 19, it is possible that they would still be able to do so even with Covid 

**Cited:** ['P2']  **Error:** None

```
P2 (participedia) says Hong Kong authorities have tracked protesters through facial recognition cameras and their cell phones to curb unrest, which backs the core of the claim. P3 only describes China's general AI ambitions and does not address protester tracking. P1 and P4–P6 are unrelated to the claim. The exaggerated parts of the claim ('if they so much as do anything', follow-up detention) are not directly verified. Still, P2 supports the central assertion that facial recognition is used to identify protesters.
```

## av-0729  gold=NEE  pred=Refuted (0.88)  edge=condition_mismatch,multi_part,topical_distractor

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
The claim says heat-based home remedies (steam, hot gargles, hot tea) kill the virus in 4 days. The WHO (P2, P5) states plainly that home remedies do not cure Covid-19. The Guardian (P1) likewise debunks steam and hot water as a cure or prevention. P4 and P6 deal with an unrelated breath-holding myth and do not bear on this claim.
```

## av-0511  gold=NEE  pred=Refuted (0.88)  edge=topical_distractor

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

**Cited:** ['P3', 'P6', 'P5']  **Error:** None

```
P5 explains that the claim rests on Myanmar launching its own satellite built with Japanese technology. Nikkei (P3, P6) reports that this is an earth observation satellite meant for agriculture, disaster prevention and pollution monitoring. P6 explicitly says it will not deliver free internet access. P1, P7 and P8 are off-topic, and P2 agrees with Nikkei but has no named source.
```

## av-2256  gold=NEE  pred=Refuted (0.50)  edge=multi_part,partial_support,topical_distractor

**Claim:** People catching and spreading chickenpox have been vaccinated.

- [P1] gold not_applicable, tier 1: Q: After the vaccine for chickenpox rolled out did cases drop?
A: Yes From 1995 to 2001, chickenpox hospitalizations declined by 72 percent and deaths, among those 50 years old and younger, decreased by 75% or more.
- [P2] gold irrelevant, tier 1: Q: Has a COVID-19 cure been found from the date of this claim?
A: While some western, traditional or home remedies may provide comfort and
alleviate symptoms of mild COVID-19, there are no medicines that have been
shown to prevent or cure the disease.
- [P3] gold irrelevant, tier 2: Q: How many people have died as a result of COVID-19 in the United States as of 13 March 2020?
A: 43
- [P4] gold irrelevant, tier 4: Q: Have there been reports of people going to ERs with fungal lung infections from wearing masks?
A: No There are no news reports on people going to ERs with fungal lung infections from wearing masks.
- [P5] gold supports, tier 1: Q: Can you catch chicken pox after vaccination?
A: Yes A case-control study conducted from 1997 to 2003 showed that 1 dose of vaccine was 97% effective in the first year after vaccination and 86% effective in the second year. From the second to eighth year after vaccination, the vaccine effectivenes
- [P6] gold irrelevant, tier 1: Q: Have there been confirmed cases of COVID-19 in children?
A: Yes There has been confirmed cases of COVID-19 in children.

**Cited:** ['P5', 'P1']  **Error:** None

```
P5 (CDC) confirms that breakthrough chickenpox can occur after vaccination, but it also reports high vaccine effectiveness (97% in year one, 81–86% through year eight). P1 (CDC) shows hospitalizations fell 72% and deaths fell 75% or more after the vaccine was introduced. Together these contradict the implication that the people catching and spreading chickenpox are vaccinated people. Still, a literal reading ("some vaccinated people catch it") is partly consistent with P5, so confidence is moderate.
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
P6 reports the Tom's Guide continuous web-surfing test over 5G at 150 nits, in which the iPhone 16 Pro Max lasted 18 hours 6 minutes. That is well under 30 hours and directly contradicts the claim. The other passages measure different things: P4 gives Apple's video playback figures, P5 a mixed-usage test, and P1 a different real-life test. None of them concerns continuous web browsing.
```

## cx-s04-remove_key  gold=NEE  pred=Supported (0.85)  edge=comparison,entity_version_mismatch,topical_distractor

**Claim:** The iPhone 16 Pro Max has longer battery life than the iPhone 15 Pro Max.

- [P1] gold irrelevant, tier 1: The Tom's Guide battery test involves continuous web surfing over 5G at 150 nits of screen brightness. [Table] iPhone 16 Pro Max | TBA | 18:06; iPhone 15 Pro Max | 4,422 mAh | 14:02; iPhone 16 Pro | 14:07; iPhone 15 Pro | 10:53.
- [P2] gold not_applicable, tier 2: The comparison involved talking on the phone, texting via chat apps, scrolling social media, playing games ... The iPhone lasted for 28 hours and 14 minutes, compared to 27 hours and 18 minutes for the Galaxy phone. ... the iPhone 16 Pro Max beat the Galaxy S24 Ultra by almost an hour.
- [P3] gold irrelevant, tier 1: ... recreated real-life usage including popular apps, social media, YouTube, Slack, and more. ... Samsung Galaxy S24 Ultra: 12 hours 31 minutes ... iPhone 16 Pro Max: 11 hours 22 minutes ... Clearly, the Samsung S24 Ultra benefitted from its 5,000 mAh battery
- [P4] gold not_applicable, tier 2: ... a different battery life test, one that's meant to replicate real-life usage more realistically. ... iPhone 16 Pro Max: 11 hours and 22 minutes ... Galaxy S24 Ultra: 12 hours and 31 minutes ... More importantly, the Galaxy S24 Ultra was the winner in this test.
- [P5] gold irrelevant, tier 1: Battery capacity: 5000 mAh ... Moderate Usage ... 67h ... Very good autonomy at nearly 67 hours in moderate use
- [P6] gold irrelevant, tier 1: The Tom's Guide battery test involves continuous web surfing over 5G at 150 nits of screen brightness. [Table] iPhone 16 Pro Max | TBA | 18:06; iPhone 15 Pro Max | 4,422 mAh | 14:02; iPhone 16 Pro | 14:07; iPhone 15 Pro | 10:53.

**Cited:** ['P1', 'P6']  **Error:** None

```
P1 (duplicated as P6) reports Tom's Guide results from its continuous 5G web-surfing test at 150 nits: the iPhone 16 Pro Max lasted 18:06 and the iPhone 15 Pro Max lasted 14:02. That is a direct head-to-head comparison of the two named models under the same test condition. P2–P5 compare the iPhone 16 Pro Max against Samsung phones and say nothing about the iPhone 15 Pro Max, so they are off-target. The claim is therefore supported by P1/P6.
```

## cx-s04-low_only  gold=NEE  pred=Supported (0.85)  edge=comparison,low_reliability_only,topical_distractor

**Claim:** The iPhone 16 Pro Max has longer battery life than the iPhone 15 Pro Max.

- [P1] gold irrelevant, tier 1: The Tom's Guide battery test involves continuous web surfing over 5G at 150 nits of screen brightness. [Table] iPhone 16 Pro Max | TBA | 18:06; iPhone 15 Pro Max | 4,422 mAh | 14:02; iPhone 16 Pro | 14:07; iPhone 15 Pro | 10:53.
- [P2] gold irrelevant, tier 1: The Tom's Guide battery test involves continuous web surfing over 5G at 150 nits of screen brightness. [Table] iPhone 16 Pro Max | TBA | 18:06; iPhone 15 Pro Max | 4,422 mAh | 14:02; iPhone 16 Pro | 14:07; iPhone 15 Pro | 10:53.
- [P3] gold irrelevant, tier 1: Battery capacity: 5000 mAh ... Moderate Usage ... 67h ... Very good autonomy at nearly 67 hours in moderate use
- [P4] gold supports, tier 3: ... larger batteries are optimized to offer a huge leap in battery life. ... a huge leap in battery life — with iPhone 16 Pro Max offering the best battery life on iPhone ever.
- [P5] gold irrelevant, tier 1: ... recreated real-life usage including popular apps, social media, YouTube, Slack, and more. ... Samsung Galaxy S24 Ultra: 12 hours 31 minutes ... iPhone 16 Pro Max: 11 hours 22 minutes ... Clearly, the Samsung S24 Ultra benefitted from its 5,000 mAh battery

**Cited:** ['P1', 'P2']  **Error:** None

```
P1 (and its duplicate P2), reporting Tom's Guide's standardized 5G web-surfing test at 150 nits, shows the iPhone 16 Pro Max lasting 18:06 versus 14:02 for the iPhone 15 Pro Max, which directly supports the claim. P4 is Apple's own marketing and is an interested source, so it adds only weak corroboration. P3 and P5 compare against Samsung phones and do not address the 15 Pro Max.
```

## cx-s05-base  gold=Supported  pred=Conflicting (0.80)  edge=comparison,topical_distractor

**Claim:** The iPhone 16 Pro Max has longer battery life than the Galaxy S24 Ultra.

- [P1] gold irrelevant, tier 2: The comparison involved talking on the phone, texting via chat apps, scrolling social media, playing games ... The iPhone lasted for 28 hours and 14 minutes, compared to 27 hours and 18 minutes for the Galaxy phone. ... the iPhone 16 Pro Max beat the Galaxy S24 Ultra by almost an hour.
- [P2] gold irrelevant, tier 2: ... a different battery life test, one that's meant to replicate real-life usage more realistically. ... iPhone 16 Pro Max: 11 hours and 22 minutes ... Galaxy S24 Ultra: 12 hours and 31 minutes ... More importantly, the Galaxy S24 Ultra was the winner in this test.
- [P3] gold supports, tier 2, decisive: ... which involves surfing the web over 5G at 150 nits of screen brightness. ... the iPhone 16 Pro Max lasted 18 hours and 6 minutes ... last year's iPhone 15 Pro Max only ran for 14 hours and 2 minutes ... at 14:07, the iPhone 16 Pro ... it still saw a very healthy improvement over last year's 10:2
- [P4] gold not_applicable, tier 1: The Samsung Galaxy S24 Ultra has a 5000 mAh battery, offering 56 hours of autonomy under moderate usage. ... compared to its predecessor, the Samsung Galaxy S24 Ultra lost 12 points ... Poor autonomy while using social apps outdoors
- [P5] gold irrelevant, tier 1: Cinebench R23 / Multi Core: MacBook Air 13 M3 10C GPU | 10074 Points; MacBook Air M2 10C GPU | 8517 Points -15% ... Compared to the old M2 SoC, its performance is now around 20 % higher on average.
- [P6] gold irrelevant, tier 3: ... larger batteries are optimized to offer a huge leap in battery life. ... a huge leap in battery life — with iPhone 16 Pro Max offering the best battery life on iPhone ever.

**Cited:** ['P1', 'P2', 'P3']  **Error:** None

```
P1 (a mixed real-life test) and P3 (5G web surfing at 150 nits) show the iPhone 16 Pro Max outlasting the Galaxy S24 Ultra. P2, from a different realistic-usage test by the same outlet, shows the S24 Ultra winning by over an hour. These are reliable independent tests pointing in opposite directions, and none clearly supersedes the others. P4 covers only the S24 Ultra, P5 is off-topic, and P6 is the manufacturer and only compares against earlier iPhones.
```

## cx-s05-remove_key  gold=NEE  pred=Conflicting (0.82)  edge=comparison,topical_distractor

**Claim:** The iPhone 16 Pro Max has longer battery life than the Galaxy S24 Ultra.

- [P1] gold not_applicable, tier 1: The Samsung Galaxy S24 Ultra has a 5000 mAh battery, offering 56 hours of autonomy under moderate usage. ... compared to its predecessor, the Samsung Galaxy S24 Ultra lost 12 points ... Poor autonomy while using social apps outdoors
- [P2] gold irrelevant, tier 1: Cinebench R23 / Multi Core: MacBook Air 13 M3 10C GPU | 10074 Points; MacBook Air M2 10C GPU | 8517 Points -15% ... Compared to the old M2 SoC, its performance is now around 20 % higher on average.
- [P3] gold irrelevant, tier 3: ... larger batteries are optimized to offer a huge leap in battery life. ... a huge leap in battery life — with iPhone 16 Pro Max offering the best battery life on iPhone ever.
- [P4] gold irrelevant, tier 2: The comparison involved talking on the phone, texting via chat apps, scrolling social media, playing games ... The iPhone lasted for 28 hours and 14 minutes, compared to 27 hours and 18 minutes for the Galaxy phone. ... the iPhone 16 Pro Max beat the Galaxy S24 Ultra by almost an hour.
- [P5] gold irrelevant, tier 2: ... a different battery life test, one that's meant to replicate real-life usage more realistically. ... iPhone 16 Pro Max: 11 hours and 22 minutes ... Galaxy S24 Ultra: 12 hours and 31 minutes ... More importantly, the Galaxy S24 Ultra was the winner in this test.

**Cited:** ['P4', 'P5']  **Error:** None

```
P4 (bgr.com) reports a real-life usage test in which the iPhone 16 Pro Max lasted 28h14m against 27h18m for the Galaxy S24 Ultra. P5 (also bgr.com) reports a different real-life test in which the Galaxy S24 Ultra won, 12h31m to 11h22m. Both are comparable independent tests of the same two devices pointing in opposite directions, and neither clearly supersedes the other. P3 is a manufacturer claim that makes no comparison to Samsung, P1 covers only the S24 Ultra, and P2 is off-topic.
```

## cx-s11-remove_key  gold=NEE  pred=Refuted (0.88)  edge=comparison,condition_mismatch,topical_distractor

**Claim:** In web-browsing tests, the Galaxy S24 Ultra lasts twice as long as the Galaxy S23 Ultra.

- [P1] gold not_applicable, tier 1: Battery capacity: 5000 mAh ... Moderate Usage ... 67h ... Very good autonomy at nearly 67 hours in moderate use
- [P2] gold irrelevant, tier 1: ... the Laptop Mag Battery Test (continuous web surfing over WiFi at 150 nits of brightness) ... That's 16:46 on adaptive settings and 16:12 at standard. ... That's four hours longer than its predecessor, my current smartphone, the Samsung Galaxy S23 (12:22) [Table] Samsung Galaxy S23 Ultra | 12:22
- [P3] gold irrelevant, tier 2: ... 3.5 hours of screen on time and going to bed with 21%. ... The day finished with 5.5 hours of screen on time ... I had 10% battery in the evening
- [P4] gold irrelevant, tier 1: ... the Laptop Mag Battery Test (continuous web surfing over WiFi at 150 nits of brightness) ... That's 16:46 on adaptive settings and 16:12 at standard. ... That's four hours longer than its predecessor, my current smartphone, the Samsung Galaxy S23 (12:22) [Table] Samsung Galaxy S23 Ultra | 12:22
- [P5] gold irrelevant, tier 1: ... the Laptop Mag Battery Test (continuous web surfing over WiFi at 150 nits of brightness) ... That's 16:46 on adaptive settings and 16:12 at standard. ... That's four hours longer than its predecessor, my current smartphone, the Samsung Galaxy S23 (12:22) [Table] Samsung Galaxy S23 Ultra | 12:22
- [P6] gold not_applicable, tier 1: ... only scored 130 points in DxOMark's detailed battery analysis, 12 points less than its predecessor. ... the battery of the Galaxy S24 Ultra runs out after just 07:45 hours instead of the more-than-15 hours ... Even when using the GPS module, the runtime is shorter than its predecessor.

**Cited:** ['P2']  **Error:** None

```
P2 (duplicated as P4 and P5) reports the Laptop Mag continuous web-surfing test: the S24 Ultra lasted 16:46 (adaptive) or 16:12 (standard), against 12:22 for the S23 Ultra. That is about four hours longer, roughly 1.35x, not double. P6 reports DxOMark results in which the S24 Ultra actually trails its predecessor in some tests, and P1 and P3 are not about web browsing. The web-browsing evidence therefore directly contradicts the 'twice as long' figure.
```

## cx-s14-remove_key  gold=NEE  pred=Supported (0.75)  edge=comparison,condition_mismatch,multi_part,topical_distractor

**Claim:** In Laptop Mag's web-surfing test, the Galaxy S24 Ultra lasted over 16 hours, more than four hours longer than the Galaxy S23 Ultra.

- [P1] gold not_applicable, tier 1: ... only scored 130 points in DxOMark's detailed battery analysis, 12 points less than its predecessor. ... the battery of the Galaxy S24 Ultra runs out after just 07:45 hours instead of the more-than-15 hours ... Even when using the GPS module, the runtime is shorter than its predecessor.
- [P2] gold not_applicable, tier 1: The Samsung Galaxy S24 Ultra has a 5000 mAh battery, offering 56 hours of autonomy under moderate usage. ... compared to its predecessor, the Samsung Galaxy S24 Ultra lost 12 points ... Poor autonomy while using social apps outdoors
- [P3] gold irrelevant, tier 3: M4 Pro: Up to 24 hours video streaming. Up to 17 hours wireless web. ... Video streaming battery life tested with 1080p content in Safari while connected to Wi-Fi. Wireless web battery life tested by browsing 25 popular websites while connected to Wi-Fi. Display brightness set to 8 clicks from the b
- [P4] gold irrelevant, tier 1: ... the Laptop Mag Battery Test (continuous web surfing over WiFi at 150 nits of brightness) ... That's 16:46 on adaptive settings and 16:12 at standard. ... That's four hours longer than its predecessor, my current smartphone, the Samsung Galaxy S23 (12:22) [Table] Samsung Galaxy S23 Ultra | 12:22
- [P5] gold irrelevant, tier 1: ... the Laptop Mag Battery Test (continuous web surfing over WiFi at 150 nits of brightness) ... That's 16:46 on adaptive settings and 16:12 at standard. ... That's four hours longer than its predecessor, my current smartphone, the Samsung Galaxy S23 (12:22) [Table] Samsung Galaxy S23 Ultra | 12:22
- [P6] gold irrelevant, tier 1: ... the Laptop Mag Battery Test (continuous web surfing over WiFi at 150 nits of brightness) ... That's 16:46 on adaptive settings and 16:12 at standard. ... That's four hours longer than its predecessor, my current smartphone, the Samsung Galaxy S23 (12:22) [Table] Samsung Galaxy S23 Ultra | 12:22

**Cited:** ['P4', 'P5', 'P6']  **Error:** None

```
P4 (duplicated in P5 and P6) reports Laptop Mag's own battery test, continuous web surfing over WiFi at 150 nits, with the Galaxy S24 Ultra lasting 16:46 on adaptive and 16:12 on standard settings. It lists the Galaxy S23 Ultra at 12:22 and calls this four hours longer. At adaptive settings the gap is 4:24, which matches 'more than four hours', though at standard settings it is only 3:50. The DxOMark results in P1 and P2 come from a different test methodology and do not bear on the Laptop Mag figures, and P3 concerns an unrelated Apple product.
```

## cx-s19-remove_key  gold=NEE  pred=Supported (0.60)  edge=entity_version_mismatch,quantity_mismatch,topical_distractor

**Claim:** The 16-inch MacBook Pro with M4 Pro lasts more than 20 hours of web browsing on a charge.

- [P1] gold irrelevant, tier 1: Battery capacity: 5000 mAh ... Moderate Usage ... 67h ... Very good autonomy at nearly 67 hours in moderate use
- [P2] gold irrelevant, tier 3: M4 Pro: Up to 24 hours video streaming. Up to 17 hours wireless web. ... Video streaming battery life tested with 1080p content in Safari while connected to Wi-Fi. Wireless web battery life tested by browsing 25 popular websites while connected to Wi-Fi. Display brightness set to 8 clicks from the b
- [P3] gold irrelevant, tier 3: M4 Pro: Up to 24 hours video streaming. Up to 17 hours wireless web. ... Video streaming battery life tested with 1080p content in Safari while connected to Wi-Fi. Wireless web battery life tested by browsing 25 popular websites while connected to Wi-Fi. Display brightness set to 8 clicks from the b
- [P4] gold not_applicable, tier 2: ... with some models and configurations reaching up to 24 hours—the longest ever offered in a Mac.
- [P5] gold irrelevant, tier 1: The MacBook Pro 16 M4 lasted an astounding 20 hours and 46 minutes on the Laptop Mag battery test. ... Our proprietary battery test benchmark sets a laptop to 150 nits of brightness ... We set our laptops to a lower brightness than Apple's web benchmark ... Apple's web surfing claim for the MacBook 

**Cited:** ['P5']  **Error:** None

```
P5 (LaptopMag, an independent reviewer) reports that the 16-inch MacBook Pro M4 Pro lasted 20 hours 46 minutes on its web-surfing battery test, which exceeds 20 hours. P2 and P3 (Apple) list up to 17 hours of wireless web, but at a brighter display setting. P5 says explicitly that its test ran at lower brightness than Apple's benchmark, so the two figures measure different conditions rather than truly conflicting. The independent measurement directly supports the claim, though the claim does not specify test conditions.
```

## cx-s20-remove_key  gold=NEE  pred=Refuted (0.86)  edge=condition_mismatch,quantity_mismatch,topical_distractor

**Claim:** The 16-inch MacBook Pro with M4 Pro lasted 24 hours in Laptop Mag's battery test.

- [P1] gold not_applicable, tier 2: ... with some models and configurations reaching up to 24 hours—the longest ever offered in a Mac.
- [P2] gold irrelevant, tier 1: ... the Laptop Mag Battery Test (continuous web surfing over WiFi at 150 nits of brightness) ... That's 16:46 on adaptive settings and 16:12 at standard. ... That's four hours longer than its predecessor, my current smartphone, the Samsung Galaxy S23 (12:22) [Table] Samsung Galaxy S23 Ultra | 12:22
- [P3] gold irrelevant, tier 1: Battery life - More stamina than its predecessor despite a smaller battery ... its battery has shrunk ever so slightly from 5,050 mAh to 4,700 mAh ... our test revealed that the Pixel 9 Pro possesses even more stamina than the Pixel 8 Pro.
- [P4] gold irrelevant, tier 1: The MacBook Pro 16 M4 lasted an astounding 20 hours and 46 minutes on the Laptop Mag battery test. ... Our proprietary battery test benchmark sets a laptop to 150 nits of brightness ... We set our laptops to a lower brightness than Apple's web benchmark ... Apple's web surfing claim for the MacBook 
- [P5] gold irrelevant, tier 1: The MacBook Pro 16 M4 lasted an astounding 20 hours and 46 minutes on the Laptop Mag battery test. ... Our proprietary battery test benchmark sets a laptop to 150 nits of brightness ... We set our laptops to a lower brightness than Apple's web benchmark ... Apple's web surfing claim for the MacBook 
- [P6] gold not_applicable, tier 3: M4 Pro: Up to 24 hours video streaming. Up to 17 hours wireless web. ... Video streaming battery life tested with 1080p content in Safari while connected to Wi-Fi. Wireless web battery life tested by browsing 25 popular websites while connected to Wi-Fi. Display brightness set to 8 clicks from the b

**Cited:** ['P4', 'P5', 'P6']  **Error:** None

```
Laptop Mag's own results (P4/P5) put the 16-inch MacBook Pro M4 at 20 hours 46 minutes on its 150-nit web-surfing battery test, short of 24 hours, and the headline asks whether it made it to 24 hours. The article compares this result against Apple's M4 Pro claim, so it appears to describe the M4 Pro model. The 24-hour figure comes from Apple's video-streaming claim (P6, P1), which is a different test, not Laptop Mag's result.
```

## cx-s23-remove_key  gold=NEE  pred=Supported (0.88)  edge=comparison,entity_version_mismatch,topical_distractor

**Claim:** The M3 MacBook Air is faster than the M1 MacBook Air.

- [P1] gold irrelevant, tier 1: Cinebench R23 / Multi Core: MacBook Air 13 M3 10C GPU | 10074 Points; MacBook Air M2 10C GPU | 8517 Points -15% ... Compared to the old M2 SoC, its performance is now around 20 % higher on average.
- [P2] gold irrelevant, tier 2: I kicked the benchmarking off with Geekbench 6. ... [Table] Single-Core: MacBook Air M3 2997 | MacBook Air M2 2578 | MacBook Air M1 2375. Multi-Core: MacBook Air M3 11617 | MacBook Air M2 9654 | MacBook Air M1 8707.
- [P3] gold not_applicable, tier 1: Cinebench R23 / Multi Core: MacBook Air 13 M3 10C GPU | 10074 Points; MacBook Air M2 10C GPU | 8517 Points -15% ... Compared to the old M2 SoC, its performance is now around 20 % higher on average.
- [P4] gold irrelevant, tier 2: I kicked the benchmarking off with Geekbench 6. ... [Table] Single-Core: MacBook Air M3 2997 | MacBook Air M2 2578 | MacBook Air M1 2375. Multi-Core: MacBook Air M3 11617 | MacBook Air M2 9654 | MacBook Air M1 8707.
- [P5] gold irrelevant, tier 1: The Samsung Galaxy S24 Ultra has a 5000 mAh battery, offering 56 hours of autonomy under moderate usage. ... compared to its predecessor, the Samsung Galaxy S24 Ultra lost 12 points ... Poor autonomy while using social apps outdoors

**Cited:** ['P2', 'P4']  **Error:** None

```
P2 (duplicated as P4) is an independent beebom.com review that benchmarked the M1 and M3 MacBook Air directly in Geekbench 6. The M3 scored 2997 single-core and 11617 multi-core, against 2375 and 8707 for the M1, so the M3 is clearly faster. P1/P3 compare the M3 only with the M2, which supports the trend but does not address the M1, and P5 is about a phone battery and is irrelevant.
```

## cx-s23-low_only  gold=NEE  pred=Supported (0.93)  edge=comparison,low_reliability_only,quantity_mismatch,topical_distractor

**Claim:** The M3 MacBook Air is faster than the M1 MacBook Air.

- [P1] gold irrelevant, tier 1: The Samsung Galaxy S24 Ultra has a 5000 mAh battery, offering 56 hours of autonomy under moderate usage. ... compared to its predecessor, the Samsung Galaxy S24 Ultra lost 12 points ... Poor autonomy while using social apps outdoors
- [P2] gold irrelevant, tier 1: Cinebench R23 / Multi Core: MacBook Air 13 M3 10C GPU | 10074 Points; MacBook Air M2 10C GPU | 8517 Points -15% ... Compared to the old M2 SoC, its performance is now around 20 % higher on average.
- [P3] gold irrelevant, tier 2: I kicked the benchmarking off with Geekbench 6. ... [Table] Single-Core: MacBook Air M3 2997 | MacBook Air M2 2578 | MacBook Air M1 2375. Multi-Core: MacBook Air M3 11617 | MacBook Air M2 9654 | MacBook Air M1 8707.
- [P4] gold supports, tier 3: With M3, MacBook Air is up to 60 percent faster than the model with the M1 chip ... Game titles like No Man's Sky run up to 60 percent faster than the 13-inch MacBook Air with the M1 chip. ... Working in Excel spreadsheets is up to 35 percent faster than the 13-inch model with the M1 chip ... It als
- [P5] gold irrelevant, tier 2: I kicked the benchmarking off with Geekbench 6. ... [Table] Single-Core: MacBook Air M3 2997 | MacBook Air M2 2578 | MacBook Air M1 2375. Multi-Core: MacBook Air M3 11617 | MacBook Air M2 9654 | MacBook Air M1 8707.

**Cited:** ['P3', 'P5']  **Error:** None

```
P3 (duplicated as P5) is an independent benchmark from beebom that directly compares the two machines in Geekbench 6. The MacBook Air M3 scores 2997 single-core and 11617 multi-core, against 2375 and 8707 for the M1. P4 is Apple's own claim of up to 60% faster than M1, so as an interested source it only corroborates. P2 compares M3 to M2, not M1, and P1 is off-topic.
```

## cx-s24-remove_key  gold=NEE  pred=Refuted (0.80)  edge=comparison,condition_mismatch,entity_version_mismatch,topical_distractor

**Claim:** In Geekbench multi-core tests, the M3 MacBook Air scores about 45% higher than the M1 MacBook Air.

- [P1] gold not_applicable, tier 1: Cinebench R23 / Multi Core: MacBook Air 13 M3 10C GPU | 10074 Points; MacBook Air M2 10C GPU | 8517 Points -15% ... Compared to the old M2 SoC, its performance is now around 20 % higher on average.
- [P2] gold irrelevant, tier 1: ... the Laptop Mag Battery Test (continuous web surfing over WiFi at 150 nits of brightness) ... That's 16:46 on adaptive settings and 16:12 at standard. ... That's four hours longer than its predecessor, my current smartphone, the Samsung Galaxy S23 (12:22) [Table] Samsung Galaxy S23 Ultra | 12:22
- [P3] gold irrelevant, tier 2: I kicked the benchmarking off with Geekbench 6. ... [Table] Single-Core: MacBook Air M3 2997 | MacBook Air M2 2578 | MacBook Air M1 2375. Multi-Core: MacBook Air M3 11617 | MacBook Air M2 9654 | MacBook Air M1 8707.
- [P4] gold irrelevant, tier 1: Cinebench R23 / Multi Core: MacBook Air 13 M3 10C GPU | 10074 Points; MacBook Air M2 10C GPU | 8517 Points -15% ... Compared to the old M2 SoC, its performance is now around 20 % higher on average.
- [P5] gold irrelevant, tier 1: Cinebench R23 / Multi Core: MacBook Air 13 M3 10C GPU | 10074 Points; MacBook Air M2 10C GPU | 8517 Points -15% ... Compared to the old M2 SoC, its performance is now around 20 % higher on average.

**Cited:** ['P3']  **Error:** None

```
P3 gives Geekbench 6 multi-core scores of 11617 for the M3 MacBook Air and 8707 for the M1 MacBook Air. That works out to about 33% higher, not about 45%, so the claimed figure is contradicted. P1, P4 and P5 cover Cinebench and the M2 comparison, and P2 is unrelated, so none of them affect the claim.
```

## cx-s26-add_contra  gold=Conflicting  pred=Supported (0.72)  edge=conflict_equal_tier,topical_distractor

**Claim:** In Mrwhosetheboss's 2023 real-life battery test, the base iPhone 15 lasted more than nine and a half hours.

- [P1] gold refutes, tier 2, decisive: Apple’s numbers aside, it's the real-life figures that we’re interested in, and Mrwhosetheboss put the latest models to the test. ... It’s the iPhone 15 Plus, which came out on top with 13 hours and 19 minutes, a whole 1 hour and 40 more... The iPhone 15 Pro Max clocked in at 11 hours 41, more than 
- [P2] gold irrelevant, tier 1: ... recreated real-life usage including popular apps, social media, YouTube, Slack, and more. ... Samsung Galaxy S24 Ultra: 12 hours 31 minutes ... iPhone 16 Pro Max: 11 hours 22 minutes ... Clearly, the Samsung S24 Ultra benefitted from its 5,000 mAh battery
- [P3] gold irrelevant, tier 2: ... a different battery life test, one that's meant to replicate real-life usage more realistically. ... iPhone 16 Pro Max: 11 hours and 22 minutes ... Galaxy S24 Ultra: 12 hours and 31 minutes ... More importantly, the Galaxy S24 Ultra was the winner in this test.
- [P4] gold irrelevant, tier 1: The Tom's Guide battery test involves continuous web surfing over 5G at 150 nits of screen brightness. [Table] iPhone 16 Pro Max | TBA | 18:06; iPhone 15 Pro Max | 4,422 mAh | 14:02; iPhone 16 Pro | 14:07; iPhone 15 Pro | 10:53.
- [P5] gold supports, tier 2, decisive: Of the newest generation phones, the iPhone 15 Pro died first, followed by the iPhone 15. ... The 15 Pro lasted for 9 hours and 20 minutes. The base iPhone 15 endured another half an hour, clocking in at just under 10 hours of runtime. ... The 15 Pro Max easily lapped the field, ... hitting 11 hours
- [P6] gold irrelevant, tier 1: Battery life - More stamina than its predecessor despite a smaller battery ... its battery has shrunk ever so slightly from 5,050 mAh to 4,700 mAh ... our test revealed that the Pixel 9 Pro possesses even more stamina than the Pixel 8 Pro.

**Cited:** ['P5', 'P1']  **Error:** None

```
P5 (9to5mac) reports that in Mrwhosetheboss's test the iPhone 15 Pro died first at 9 hours 20 minutes. It says the base iPhone 15 lasted about another half hour, "just under 10 hours", which is above nine and a half. P1 gives the iPhone 15 as 9 hours 15 minutes, but contradicts itself by also ranking the 15 Pro (9 hours 20) dead last, below the iPhone 15. That suggests P1's figure is a typo, and its ranking agrees with P5 that the iPhone 15 outlasted 9 hours 20. P2, P3, P4 and P6 cover other tests or devices and do not bear on the claim.
```
