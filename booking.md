---
layout: page
title: Book Me
permalink: /booking/
redirect_from:
  - /book-me/
---

<div class="booking-intro" markdown="1">
I’m an experienced and passionate speaker who would love to speak or run a workshop at your event. I hope this information makes it easier for you to integrate what I offer with the needs of your organization.
</div>

<p class="talk-actions">
  <a class="talk-button talk-button--primary" href="/contact/">Contact me</a>
  <a class="talk-button" href="/talks/">See my talks</a>
  <a class="talk-button" href="/workshops/">See my workshops</a>
</p>

<nav class="talk-toc booking-toc" aria-label="On this page">
  <span class="talk-toc-label">On this page:</span>
  <ul>
    <li><a href="#speaker-kit">Speaker kit</a></li>
    <li><a href="#my-first-duty">My first duty</a></li>
    <li><a href="#what-i-offer">What I offer</a></li>
    <li><a href="#scheduling-me">Scheduling</a></li>
    <li><a href="#my-expectations-from-event-organizers">What I ask of organizers</a></li>
    <li><a href="#things-that-help-me">Things that help me</a></li>
  </ul>
</nav>

<section class="talk-section booking-section speaker-kit" aria-labelledby="speaker-kit">
  <h2 id="speaker-kit">Speaker kit</h2>
  <p>Everything you need for your event page and program. Feel free to copy any of it.</p>

  <div class="speaker-kit-grid">
    <div class="speaker-kit-bios">
      <h3>Short bio</h3>
      <p>Anjuan Simmons is an engineering leader, speaker, and writer with more than 20 years in the technology industry. Anjuan helps teams build software and helps everyone around them understand it.</p>

      <h3>Longer bio</h3>
      <p>Anjuan Simmons is an engineering leader, speaker, writer, and self-described Technology Translator: someone who helps teams build software and helps everyone around them understand what is being built and why it matters. Anjuan has more than 20 years of experience in the technology industry and has led engineering teams at companies including GitHub and Help Scout. Anjuan speaks at conferences around the world, including LeadDev, NDC, Craft Conference, and RailsConf, on engineering leadership, AI, burnout, and inclusion. Anjuan holds a bachelor's degree in electrical engineering from The University of Texas at Austin and an MBA from Texas A&amp;M University.</p>
    </div>

    <figure class="speaker-kit-photo">
      <img src="{{ '/images/thumbs/Anjuan-May-2020-FINAL.jpg' | relative_url }}" alt="Headshot of Anjuan Simmons" width="640" height="674" loading="lazy" decoding="async">
      <figcaption><a href="{{ '/images/Anjuan-May-2020-FINAL.jpg' | relative_url }}" download>Download my headshot</a> (JPEG, 2098 by 2208 pixels)</figcaption>
    </figure>
  </div>

  <h3>Talk topics</h3>
  <ul class="speaker-kit-topics">
    {% for group in site.data.talks %}
    <li><strong>{{ group.section }}:</strong> {% for talk in group.talks %}<a href="{{ talk.url | relative_url }}">{{ talk.title }}</a>{% unless forloop.last %}; {% endunless %}{% endfor %}</li>
    {% endfor %}
  </ul>

  <h3>Recordings</h3>
  <ul class="speaker-kit-recordings">
    {% for group in site.data.talks %}{% for talk in group.talks %}{% if talk.youtube %}
    <li><a href="https://www.youtube.com/watch?v={{ talk.youtube }}">{{ talk.title }}</a>{% if talk.recording %}, {{ talk.recording }}{% endif %}</li>
    {% endif %}{% endfor %}{% endfor %}
  </ul>

  <h3>What attendees say</h3>
  <ul class="talk-quotes speaker-kit-quotes">
    <li class="talk-quote">
      <blockquote><p>Speaker with a fantastic ability to tackle tough and sensitive subjects with honesty, grace and respect.</p></blockquote>
      <p class="talk-quote-by">Craft Conference attendee, on <a href="{{ '/talks/lending-privilege/' | relative_url }}">Lending Privilege</a></p>
    </li>
    <li class="talk-quote">
      <blockquote><p>Anjuan Simmons' talk on Lending Privilege was a real highlight, and started a lot of discussions in our sysdev-team which I think will really help us make our workplace more inclusive.</p></blockquote>
      <p class="talk-quote-by">Craft Conference attendee</p>
    </li>
    <li class="talk-quote">
      <blockquote><p>Leadership lessons from the Agile Manifesto talk by @anjuan was full of wise and useful tips!</p></blockquote>
      <p class="talk-quote-by">Tamara Forza, LeadDev London, on <a href="{{ '/talks/leadership-lessons-from-the-agile-manifesto/' | relative_url }}">Leadership Lessons from the Agile Manifesto</a></p>
    </li>
  </ul>
</section>

<section class="talk-section booking-section" markdown="1">

## My First Duty

The first duty of a speaker is to provide a high quality experience for the audience. I take this duty very seriously. My job is to operate at a high level of excellence while I'm on stage and in all interactions. I will be fully present whether I'm on stage, sitting on a panel, or mingling with attendees. This is the trust into which I enter when I agree to take part in your event.

</section>

<section class="talk-section booking-section" markdown="1">

## What I Offer

I provide professionalism, preparedness, promptness, and a pleasant attitude. When I arrive at your event, my goal is to serve your attendees, help anywhere I can, and provide a hassle-free experience for organizers and volunteers. Just let me know what you need me to do, and I'll take care of the rest.

<ul class="booking-cards">
  <li class="booking-card">
    <h3>A spare talk, ready to go</h3>
    <p>If you need me to cover a slot because of a last minute cancellation by another speaker, I’ll be happy to do so. I always have a spare talk ready.</p>
  </li>
  <li class="booking-card">
    <h3>Help promoting your event</h3>
    <p>If your event is public, I will share it across my online profiles. I’ll also share any promotions.</p>
  </li>
  <li class="booking-card">
    <h3>Prompt replies</h3>
    <p>I’ll promptly respond to any questions or requests for information and do my best to help you publicize your event.</p>
  </li>
  <li class="booking-card">
    <h3>Recordings and slides to share</h3>
    <p>I’m happy to let you share recordings, photographs, and the slides from my talks or workshops.</p>
  </li>
</ul>

</section>

<section class="talk-section booking-section" markdown="1">

## Scheduling Me

There is no official list of my speaking schedule so the best way to see if I'm available for your event is to [contact me](/contact/).

</section>

<section class="talk-section booking-section" markdown="1">

## My Expectations from Event Organizers

I will deliver an experience that your attendees will remember long after your conference has ended, and, in exchange, I ask for the following:

<ul class="booking-cards booking-cards--wide">
  <li class="booking-card">
    <h3>Travel and Expenses</h3>
    <p>I’m an independent speaker without the support of a large corporation. So, I currently cannot sponsor your event. In fact, I’ll need my travel and expenses to be covered by you. I’m based in Houston, TX so this means that I’ll need my round-trip flight from George Bush Intercontinental Airport (IAH) and hotel covered. I would also really appreciate it if you can provide transportation to and from the airport. Some conferences provide a code for a taxi or ride-sharing service like Uber.</p>
    <p>If your event is based in Houston, I will gladly drive to the venue. There is no need to cover my travel expenses if I can personally drive there.</p>
    <p>If your event is within driving distance but will take me more than two hours to arrive via car, I request that you provide a hotel. If traveling to your event by car takes more than four hours, I request that you provide air travel.</p>
  </li>
  <li class="booking-card">
    <h3>Reimbursement</h3>
    <p>Please reimburse me promptly. I try to make my travel arrangements well in advance to obtain the best prices, and delays in payment usually mean that I have to float the balance on my credit card over several weeks. I prefer to pay my credit card off in full every month so this is a big inconvenience for me. I understand that some organizers want to wait until after the event to reimburse speakers, but this can be a big burden, especially for speakers who do several events a year.</p>
  </li>
  <li class="booking-card">
    <h3>Payment</h3>
    <p>Of course, I enjoy being paid my speaking fee, but I often waive it for non-profits or small local events. Contact me, and we can discuss pricing. However, if you cannot pay me, please be transparent because that makes the discussion easier for both of us.</p>
  </li>
</ul>

</section>

<section class="talk-section booking-section" markdown="1">

## Things That Help Me

I'll bring a MacBook Pro and adapter to connect it to most modern projectors. All you need to provide is the projector, screen, and microphone. I have a slight preference for lapel (lavallière) microphones, but I am adept at using handheld microphones.

I appreciate events that have a Code of Conduct because that sets a tone of safety and inclusiveness.

</section>

<section class="workshop-cta" aria-labelledby="booking-cta-heading">
  <h2 id="booking-cta-heading">Invite me to your event</h2>
  <p>Tell me about your event, your audience and the date you have in mind, and I’ll let you know if I’m available.</p>
  <p class="talk-actions">
    <a class="talk-button talk-button--primary" href="/contact/">Contact me</a>
    <a class="talk-button" href="/talks/">See my talks</a>
  </p>
</section>
