---
title: "Giving Software Developers AI Chainsaws"
author: anjuan
layout: post
date: "2026-12-15"
permalink: /blog/give-software-developers-ai-chainsaws/
categories:
  - Tech
  - Leadership
excerpt: "The introduction of chainsaws doubled the output of lumberjacks, shrank their ranks, and forever changed the lumber industry providing lessons for developers, leaders, and companies facing AI disruption."
comments: true
image: "/images/ai-chainsaws.png"
---

{% include image.html url="/images/ai-chainsaws.png" alt="Graphic novel illustration of a man in logging gear holding a modern chainsaw at rest in a misty forest clearing, while an older 1940s logger beside him leans on a long two-man crosscut saw and studies the chainsaw with a skeptical frown" %}


In the summer of 1941, a forest fire burned along Tumble Creek in Oregon's Willamette National Forest, and the U.S. Forest Service used it to run a contest. On one side were 90 lumberjacks with axes and crosscut saws. On the other were six men running two gas-powered saws. After 14 hours, the hand crews had dropped 320 dead trees. The six men with power saws had dropped 220. The manual hand saw crews averaged cutting down a tree every two hours. The men using power saws were able to average out to one tree falling every eight minutes.[^1]

Theodore Flynn, the Forest Service engineer who built those saws, told TIME, "The day of hand falling will be practically gone in two years." One of the lumberjacks who worked that fire was more blunt: "I've pulled a crosscut for the last time."[^1]

I've been reading about what the chainsaw did to the lumberjack trade, because I think software development is standing on its own Tumble Creek right now. The history doesn't tell us exactly what will happen with AI. But I think it will rhyme more than we expect.

**The first saws were terrible.** The machines in that 1941 contest weighed about 130 pounds and needed two men to run them.[^1] One historian described the early power saws as loud and nasty machines that "spit oil" and "spit gas."[^2] Some early models would stall if you tipped them on their side, which is a problem when your job is cutting trees down.[^2]

Plenty of lumberjacks wanted nothing to do with them. When salesmen showed up with the new saws, some crews "chased them off and wouldn't consider anything to replace the misery whips," which is what lumberjacks called the two-man crosscut saw.[^3] Part of that was pride. Part of it was fear that fewer men would be needed in the woods.[^2]

Their fears were justified, but being afraid wouldn't prepare them for the future of their industry.

**The saws got better, and then they got everywhere.** World War II created a labor shortage in the forests and a demand for wood, and companies that had ignored power saws started buying them.[^4] By 1950, the first one-man chainsaws were on the market. By 1959, a one-man saw weighed about 12 kilograms, a fraction of the 60-plus kilograms of the early two-man machines.[^5] In 1947, a lumberjack named Joe Cox studied how timber beetle larvae chewed through wood, designed a new saw chain in his basement, and sold $300,000 of it in his first year.[^3]

Flynn's two-year prediction was wrong. It took more than a decade. But the lumberjacks who bet that the misery whip would win were a lot more wrong.

**Output went up. Jobs went down. The jobs that remained changed.** In British Columbia, the productivity of loggers more than doubled between 1949 and 1962, rising 103 percent while employment fell 25 percent.[^6] In the United States, logging employment fell 28 percent between 1950 and 1970 while the amount of wood harvested rose 31 percent.[^7] Look inside that U.S. number and the story gets more specific. Laborers in logging fell 45 percent. Craftsmen rose 74 percent, and machine operators rose 36 percent.[^7]

Sweden went furthest. Between 1960 and 1990, forest work productivity rose from 2.3 to 12.5 cubic meters per worker per day. The forest workforce fell by 90 percent over 40 years, from 100,000 people to 10,000.[^8]

The people who stayed did a different job. A forest history article published by Switzerland's federal forest research institute put it this way: the chainsaw turned the lumberjack from a disdained day laborer into a respected machine operator.[^5] The work moved from muscle to judgment, maintenance, and running the machine well.

**Faster wasn't safer.** In 1967, Swedish forestry recorded more than 11,000 accidents and 38 deaths, and about 70 percent of those accidents happened during chainsaw work. That same year, between 38 and 58 percent of forest workers in northern Sweden had vibration white finger, a nerve and blood vessel injury from holding a vibrating saw all day.[^8] The safety features came after the damage: anti-vibration handles in 1964, the chain brake in 1972, and the automatic chain brake in 1982.[^5]

**Then the chainsaw got replaced too.** The tool that ended the crosscut era didn't get to keep the forest. Harvesters and feller-bunchers, machines that cut, delimb, and stack trees with an operator inside a cab, took over felling. By the 1990s, professional chainsaw operators had practically disappeared from large-scale Swedish forestry.[^8] In West Virginia, logging companies that switched to feller-bunchers saw injury claims fall from 19.4 to 5.2 per 100 workers.[^9] Even so, logging is still one of the deadliest jobs in America, with a fatal injury rate more than 30 times the rate for all workers in 2015.[^10]

Here's what I think that history says to the people building software right now.

## For software engineers

**Don't judge the tool by its first version.** If you tried an AI coding assistant two years ago, decided it was a 130-pound saw that spit oil, and never picked one up again, you're the logger chasing the salesman off the landing. The early saws really were bad. They didn't stay bad.

**Learn to sharpen the chain.** The lumberjacks who did well after the chainsaw weren't just the ones who could pull the starter cord. They could maintain the saw, sharpen the chain, and tell when it was cutting wrong. For us, that means understanding how these tools fail, verifying what they produce, and knowing when the output looks right and isn't. The laborer jobs shrank but the craftsman jobs grew.

**The notch is still yours.** A chainsaw doesn't decide where the tree falls. The lumberjack does by cutting a notch on the side in the direction the tree should go. AI can write code faster than any software developer. However, AI cannot decide what the system should do, where it should fail safely, or which tradeoff your customers can live with. Get very good at cutting the notch.

## For engineering leaders

**Build the chain brake before the injury report.** Swedish forestry got a lot faster and a lot more dangerous at the same time, and the safety features showed up years later. Faster code generation brings its own injuries: more code to review than anyone can read, security holes that look like working features, and people burning out trying to keep up. Don't wait for until the pain forces you to add review limits, tests, and guardrails.

**Be honest about who gets the gains.** In the late 1950s, as chainsaws raised output, some employers lowered piecework rates, and some workers went back to hand saws.[^5] If your people believe that every productivity gain from AI turns into a higher quota and a smaller team, don't be surprised when adoption quietly stalls. Share the gains, or people will find a reason to keep using the new tool.

**Retrain for the jobs that are growing.** The U.S. logging workforce lost laborers and gained operators and craftsmen.[^7] Your team will go through a similar shift. Put real time and budget into turning people who type code into people who direct, review, and maintain systems.

## For software companies

**Tell the truth about the numbers.** Lumberjacks feared that fewer people would be needed in the woods, and they were right. In Sweden, nine out of ten jobs went away.[^8] Pretending AI won't change your headcount math insults your people's intelligence. Tell them what you know and what you don't, and show them the path to the jobs that remain.

**Don't marry today's tool.** The chainsaw replaced the crosscut, and the harvester replaced the chainsaw. The AI tools you standardize on this year will look like a 130-pound two-man saw sooner than you expect. Invest in the skills and practices that move from tool to tool: clear requirements, good tests, strong collaboration, and people who know how to learn.

**Output growth is a choice.** U.S. loggers harvested 31 percent more wood with 28 percent fewer people.[^7] Some companies will use AI only to cut costs. Others will use it to build things they couldn't build before. The companies that win won't be the ones that just do the same work with fewer people.

## A warning for those clinging to the old ways

I understand the pride in the crosscut saw. Two lumberjacks on springboards, pulling a saw back and forth in rhythm through a giant tree, was real skill.[^6] Writing every line of code by hand is real skill too, and I love doing it, too.

But the lumberjacks who refused the chainsaw didn't protect their trade. They just left it on someone else's schedule. Flynn's two years turned into more than a decade, and that slowness fooled a lot of people into thinking the change wasn't coming. It came anyway. The engineers who wait for AI to prove itself completely before they learn it will find that by the time it has, the jobs that remain belong to people who were sharpening chains while they were still arguing.

Nobody has to love the chainsaw. But you do have to decide, soon, whether you'll be the lumberjack who learned to run it or the one telling stories about the good old days of the misery whip.


[^1]: "Labor: Loggers' End," TIME, August 11, 1941. Describes Theodore Flynn's Forest Service power saw, the Tumble Creek fire test (90 hand fallers felled 320 snags in 14 hours; six men with two power saws felled 220), the saw's weight of about 130 pounds, and both quotes (<https://time.com/archive/6765229/labor-loggers-end/>).
[^2]: Jes Burns, "A War, The Chainsaw And The 2nd Great Cutting Of The Northwest," OPB, December 1, 2016. Historian Steven Beda on early saws that were "loud," "nasty," and spit oil and gas; early saws stalling when tipped; loggers' fear that fewer workers would be needed (<https://www.opb.org/news/series/battleready/chainsaw-history-world-war-2-forests-lumber/>).
[^3]: Ellis Lucia, "A Lesson from Nature: Joe Cox and His Revolutionary Saw Chain," Journal of Forest History 25, no. 3 (July 1981): 158-165. Loggers who "chased them off and wouldn't consider anything to replace the misery whips"; Cox's beetle-inspired chain and $300,000 first-year sales after founding Oregon Saw Chain in 1947 (<https://foresthistory.org/wp-content/uploads/2020/09/JoeCox_SawChain.pdf>).
[^4]: Oregon History Project, "Timbermen Using Chainsaw, Lacomb." Chainsaws used in Oregon from the late 1930s, adoption spreading during World War II, and one-man saws by the 1950s (<https://www.oregonhistoryproject.org/articles/historical-records/timbermen-using-chainsaw-lacomb/>).
[^5]: Philip Thöny, "The History of the Chainsaw," waldwissen.net (Swiss Federal Research Institute WSL), December 12, 2007. Two-man saws over 60 kg, first one-man saw in 1950, about 12 kg by 1959, lower piecework rates sending some workers back to hand saws, the shift from day laborer to machine operator, and the dates of anti-vibration (1964), chain brake (1972), and quickstop (1982) (<https://www.waldwissen.net/en/people-and-forests/forest-history/the-history-of-the-chainsaw>).
[^6]: Richard A. Rajala, "The Evolution of West Coast Logging," Legion Magazine, November 1, 1997. Springboard falling with crosscut saws, and "the productivity of B.C. loggers jumped 103 per cent, while employment dropped by 25 per cent" between 1949 and 1962 (<https://legionmagazine.com/the-evolution-of-west-coast-logging/>).
[^7]: Charles H. Wolf and Jean W. Nolley, "Changes in the Logging Labor Force," USDA Forest Service Research Paper NE-359, 1977. Logging employment down 28 percent from 1950 to 1970 while industrial roundwood output rose 31 percent; laborers down 45.3 percent, craftsmen up 74.5 percent, operatives up 36.1 percent (<https://research.fs.usda.gov/treesearch/14484>).
[^8]: Sven-Åke Axelsson, "The Mechanization of Logging Operations in Sweden and its Effect on Occupational Safety and Health," Journal of Forest Engineering. Productivity from 2.3 to 12.5 cubic meters per man-day (1960-1990), workforce from 100,000 to 10,000 over 40 years, 1967's 11,000+ accidents and 38 deaths with about 70 percent during chainsaw work, vibration white finger in 38-58 percent of northern Swedish forest workers, and the disappearance of professional chainsaw operators from large-scale forestry by the 1990s (<https://journals.lib.unb.ca/index.php/IJFE/article/download/30184/1882525489/1882526104>).
[^9]: Jennifer L. Bell, "Changes in Logging Injury Rates Associated with Use of Feller-Bunchers in West Virginia," Journal of Safety Research 33, no. 4 (2002): 463-471. Injury claims fell from 19.4 to 5.2 per 100 workers after companies adopted feller-bunchers (<https://stacks.cdc.gov/view/cdc/199089>).
[^10]: Jill Janocha and Caleb Hopler, "The Facts of the Faller: Occupational Injuries, Illnesses, and Fatalities to Loggers, 2006-2015," Beyond the Numbers 7, no. 5, U.S. Bureau of Labor Statistics, April 2018. Logging's 2015 fatal injury rate of 132.7 per 100,000 workers, more than 30 times the all-worker rate of 3.4 (<https://www.bls.gov/opub/btn/volume-7/the-facts-of-the-faller-occupational-injuries-illnesses-and-fatalities-to-loggers-2006-2015.htm>).
