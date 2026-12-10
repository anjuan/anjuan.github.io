---
title: "Nobody Ordered This"
author: anjuan
layout: post
date: "2026-12-10"
permalink: /blog/nobody-ordered-this/
categories:
  - Tech
  - Leadership
excerpt: "Most software features go unused, AI lets teams build the wrong thing faster, and product, design, and engineering deciding together beats any tool."
comments: true
image: "/images/nobody-ordered-this.png"
---

{% include image.html url="/images/nobody-ordered-this.png" alt="Graphic novel illustration of a chef sitting at a restaurant table with two coworkers, listening closely to a diner, while a robotic arm in the kitchen behind them stacks plates of food nobody ordered" %}


If you work in software development, at least one of your teams is working on something no one wants to buy.

That isn't a guess. [Pendo analyzed](https://go.pendo.io/rs/185-LQW-370/images/2019%20Feature%20Adoption%20Report%20Digital.pdf) three months of usage data across 615 software subscriptions and found that 80% of features are rarely or never used. When Ron Kohavi and Stefan Thomke wrote about [online experiments in Harvard Business Review](https://web-docs.stern.nyu.edu/executive/The%20Surprising%20Power%20of%20Online%20Experiments.pdf), they reported that at Microsoft, one-third of tested ideas improved the metrics they were designed to improve, one-third did nothing, and one-third made things worse. At Google and Bing, only about 10% to 20% of experiments produced positive results. And when [CB Insights studied](https://www.cbinsights.com/blog/startup-failure-reasons-top/) venture-backed startups that shut down since 2023, 43% of the ones with a known cause pointed to poor product-market fit.

Those are some of the best-run product organizations in the world, and most of their ideas still miss. The rest of us shouldn't assume we're doing better.

Think about a restaurant where the kitchen never talks to the dining room. The cooks are talented. The plates look beautiful. But nobody back there knows what the diners came in hungry for, so the dishes go out, sit on the table, and come back untouched. The cooks aren't the problem. The wall between the kitchen and the dining room is.

That wall shows up in software in a few familiar ways.

**We start with the solution.** A senior leader has an idea in the shower, or a big customer asks for one specific thing on a sales call. The feature gets a name and a date before anyone checks whether the problem behind it is real or shared by anyone else.

**We hand work off instead of working together.** Product writes the requirements. Design turns them into mockups. Engineering builds the mockups. Each group sees the customer through someone else's keyhole, and nobody owns the question of whether anyone will pay for the result.

**We measure output instead of outcomes.** Teams get celebrated for shipping, not for what customers did after it shipped. If the roadmap is a list of features, finishing the list looks like success, even when nobody uses what's on it.

**We can't stop once we've started.** Six months in, killing a project feels like admitting six months were wasted. So it ships, and the waste just moves into the product, where someone has to maintain it for years.

Now add AI to that kitchen.

For most of software history, building was expensive, and that expense acted as a filter. When a feature took a team two quarters, people argued about whether it was worth it. Those arguments were annoying, but they killed a lot of bad ideas. AI is quietly removing that filter. A coding agent will build exactly what you asked for, quickly and without complaint. It won't ask who the feature is for. It won't mention that the last three features like it went unused. And a working prototype by Friday afternoon can feel like validation when it's really just a faster way to be wrong.

AI makes the kitchen faster. If the kitchen still isn't talking to the dining room, you just get more untouched plates, sooner.

So, the most important work in a software company isn't writing code faster. It's deciding together what is worth building at all. Product brings the customer and the business case. Design brings how people actually behave, which is rarely how we imagine they will. Engineering brings what's possible, what's expensive, and often a simpler way to solve the problem than anyone in the room proposed. No model can replace three people who trust each other, sitting with a frustrated customer, and walking out with the same understanding of the problem. That partnership will have a bigger impact than any tool you can buy.

Here are a few ways to build it.

**Send a trio to talk to customers.** Teresa Torres calls it the [product trio](https://www.producttalk.org/product-trios/): a product manager, a designer, and an engineer who do discovery together instead of handing it off. Put all three in the same customer conversations. An engineer who has heard a customer describe the problem in their own words builds a different solution than one who read about it in a ticket.

**Write down the bet before you build.** Before any significant work starts, write a few sentences together. Who is this for? What will they do differently once it exists? What will we see in 30 or 60 days if we're right, and what will we do if we're wrong? Have all three disciplines sign off on it. It's much easier to kill a feature against a sentence everyone agreed to than against someone's feelings.

**Spend AI speed on experiments, not releases.** Point the new speed at learning. Use AI to build three rough prototypes in the time it used to take to build one, put them in front of real customers, and throw away the two that don't land. Cheap code should make it easier to say no, not harder.

**Give everyone the right to ask, "Who's going to pay for this?"** Make it normal, even expected, for an engineer in sprint planning or a designer in a review to ask that question without it sounding like insubordination. Then look at adoption together after launch, and be willing to remove what nobody uses.

The cooks were never the problem. The best kitchens are the ones where the chef walks out to the dining room, watches people eat, and comes back knowing what to make next. AI can make your kitchen faster. Only your people can make sure it's cooking the right thing.

So, when was the last time an engineer on your team sat in on a customer conversation?
