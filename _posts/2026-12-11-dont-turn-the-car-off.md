---
title: "Don't Turn the Car Off: Incident Management Lessons from a Dead Car Battery"
author: anjuan
layout: post
date: "2026-12-11"
permalink: /blog/dont-turn-the-car-off/
categories:
  - Tech
  - Leadership
excerpt: "A car that wouldn't start is a parable for incident response: distrust the first label, check the connection, treat running as degraded, and give every repair item an owner."
comments: true
image: "/images/dont-turn-the-car-off.png"
---

{% include image.html url="/images/dont-turn-the-car-off.png" alt="Graphic novel illustration of a man watching a tow truck driver adjust a clamp from a portable jump starter onto his car battery in a parking lot at dusk, the dashboard glowing through the windshield" %}


I woke up yesterday morning thinking a doctor's appointment would be the hardest part of my day. It wasn't. The appointment took less than ten minutes. The hardest part of my day started when I walked back out to the parking lot to drive home and my car wouldn't start.

I've paid for roadside assistance through my auto insurance for decades, and I can count on one hand the number of times I've used it. Every so often I think about cancelling it. Yesterday, I was glad I hadn't.

I opened the insurance app, requested help, and picked "dead battery" as the problem. Then I waited about 90 minutes for a truck to arrive.

The first responder was a friendly man who hooked a meter up to my battery and told me it wasn't dead. It was discharged which meant it could be recharged instead of needing to be replaced. Replacement would have been a different problem with a different fix. He connected jumper cables to my car's battery from his truck, and while his truck charged my battery, we talked. He grew up in Florida, used to fly for FedEx, and now teaches autistic kids and does roadside assistance on the side. After a while, my dashboard lit up. That felt like progress. But when I tried to start the vehicle, nothing happened. He apologized for not being able to fix it, and as he drove away, I opened the app again and asked for a tow.

The app told me the first 15 miles were free and every mile after that would cost me. I live in Houston, a lot more than 15 miles away, so I was looking at a three-digit tow bill. I just wanted to go home, so I agreed.

Another 90 minutes later, the tow truck showed up. I told the driver what had happened, and when I got to the part about jumper cables, he pursed his lips a little. He said jumper cables wouldn't do it for my car because they couldn't generate enough current. However, he was sure he could get it started. He pulled a portable jump starter out of his truck. It was about the size of a shoe box and had clamps, the kind tow operators call a jump box. He hooked it to my battery and told me to start the car.

"You sound confident," I said as I got in. The dashboard lit up again. I tried to start it. Nothing.

He didn't argue with the car. He walked back to the battery, looked at the clamps, adjusted one, and told me to try again. The engine started. The clamp on the negative terminal, he said, hadn't been making full contact the first time. He said he was confident because he had used the jump box to start his huge tow truck which made my vehicle look like a toy.

He didn't charge me, since he never towed anything. Before he left, he gave me one warning: "Don't turn the car off. If you do, it won't start again."

So I didn't. I drove straight home with the engine running the whole way. And before I went to bed, I ordered the same kind of jump box he had used, so I could start the car the next morning and drive it to the repair shop.

That's the story. Now here's what I think it says about managing software service incidents.

**The right tool depends on the system.** The first responder wasn't careless. He used the tool he had, and it was a reasonable tool for a lot of cars. It just wasn't the right tool for mine. The tow truck driver knew that from experience, and he carried something better.

Software teams run into this all the time. The playbook that works for one service doesn't work for the one next to it. Restarting the pods fixes one outage and does nothing for the next one, because the real problem is in a database connection pool or an expired certificate. If you want faster recoveries, write down what works for each system, not just what works in general. A runbook is how the tow driver's experience gets into the first responder's truck.

**Check the connection before you blame the fix.** Even with the right tool, the first try failed. If the tow driver had been less sure of himself, he might have decided the jump box didn't work either and towed my car. Instead, he checked the simplest thing first, and it was a clamp that wasn't seated.

An almost embarrassing number of outages come down to something like that clamp. A config value that didn't deploy. A feature flag set in one region and not another. A DNS change that hasn't propagated. When a fix you trust doesn't work, don't throw it away right away. Check whether it was actually applied the way you think it was.

**Running isn't the same as fixed.** When my engine started, the incident felt over. It wasn't. The tow driver was clear about it: the car is running, but don't turn it off. My car went from down to degraded, and I had to act differently because of it.

This is why status pages usually have more than two states. When a website posts that a fix has been applied and they're monitoring the results, that's my car on the drive home. Things work, but nobody is promising they'll keep working if you push them. The mistake I see teams make is declaring victory at this point, closing the incident channel, and going back to their regular work. The car is still running on a warning.

**Ordering the jump starter was a post-incident repair item.** Getting home was mitigation. Ordering the jump starter was the first item on my post-incident repair item list so I could drive it to an auto repair shop. The next one was getting a new battery from that shop.

When Google's SRE team [wrote about postmortem action items](https://static.googleusercontent.com/media/sre.google/en//static/pdf/login_spring17_09_lunney.pdf), they sorted the work into kinds of fixes, including items that mitigate the next incident and items that prevent it from happening again. They also named the most common way postmortems fail: "The most common shortcoming is lack of follow-up." The surest way to make sure an action item never gets done, they wrote, is to leave it without an owner.

Ordering the jump box was a good action item. It had an owner (me), a clear definition of done (the car starts tomorrow morning), and a deadline that mattered. It didn't fix the root cause. The repair shop still has to provide the appropriate battery for my car. But it made sure the next morning wouldn't turn into another three-hour wait in a parking lot, and it got the car to the people who could fix the real problem.

Your postmortems need both kinds of items. The repair item keeps the next incident from hurting as much, and the prevention item keeps it from happening at all. Teams that only write the big prevention items end up with a backlog nobody finishes. Teams that only write the small repair items keep buying jump starters.

**Pay for the coverage you hope not to use.** For years, roadside assistance looked like money I was wasting. On-call rotations, incident response tooling, and the hours people spend on runbooks and game days look the same way on a budget spreadsheet, right up until the day they're the only thing standing between you and a very long walk home.

When a website is down, most of us are the person standing in the parking lot. We don't control the fix. What we do control is whether we have our own jump box: a way to keep shipping, a mirror of what we depend on, a break-glass path for deploys, and a team that knows what to do while we wait.

**Be kind to the first responder.** I keep thinking about the man from Florida. He did everything he knew how to do, and then he apologized for not being able to do more. The tow driver didn't make fun of him. He pursed his lips, said what would work, and did it.

That's what a [blameless incident culture](https://sre.google/sre-book/postmortem-culture/) looks like up close. The first responder isn't the problem. He's the reason the battery got diagnosed correctly, and the reason I wasn't alone for those first 90 minutes. The second responder learned from what the first one tried. Nobody needed to be wrong for the car to start.

The hardest part of your day is rarely the one you planned for. When it shows up, measure before you trust the label, check the connection before you give up on a fix, don't turn the engine off until it's actually fixed, and order the jump starter before you go to bed.