---
title: "Project Perception: How Agentic Security Works | BRK318"
source: "https://www.youtube.com/watch?v=SAg2w_LxGEQ"
author:
  - "[[Microsoft Events]]"
published: 2026-11-20
created: 2026-12-10
description: "Stay ahead of evolving threats with Project Perception, Microsoft’s new agentic security system. See how specialized red, blue, and green team agents work together with shared security context to expo"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=SAg2w_LxGEQ)

Stay ahead of evolving threats with Project Perception, Microsoft’s new agentic security system. See how specialized red, blue, and green team agents work together with shared security context to expose weaknesses, investigate threats, prioritize risk, and strengthen defenses. Learn how coordinated multi-agent defense helps your team move from reactive security to continuous protection, while keeping people in control of critical decisions.  
  
To learn more, please check out these resources:  
\* https://aka.ms/PerceptionWeb  
\* https://aka.ms/PerceptionBlog  
\* https://aka.ms/PerceptionWeb  
  
𝗦𝗽𝗲𝗮𝗸𝗲𝗿𝘀:  
\* Naama Ben Dov  
\* Corina Feuerstein  
  
𝗦𝗲𝘀𝘀𝗶𝗼𝗻 𝗜𝗻𝗳𝗼𝗿𝗺𝗮𝘁𝗶𝗼𝗻:  
This is one of many sessions from the Microsoft Ignite 2026 event. View even more sessions on-demand and learn about Microsoft Ignite at https://ignite.microsoft.com  
  
BRK318 | English (US) | Security  
  
Breakout | (400) Expert  
  
Related Sessions:  
LTG1447 -- https://ignite.microsoft.com/sessions/LTG1447?wt.mc\_id=yt\_PLVlY3vQ8ERwQ;PLBfgIa8fyCFk  
BRK323 -- https://ignite.microsoft.com/sessions/BRK323?wt.mc\_id=yt\_PLVlY3vQ8ERwQ;PLBfgIa8fyCFk  
LTG1225 -- https://ignite.microsoft.com/sessions/LTG1225?wt.mc\_id=yt\_PLVlY3vQ8ERwQ;PLBfgIa8fyCFk  
LAB681 -- https://ignite.microsoft.com/sessions/LAB681?wt.mc\_id=yt\_PLVlY3vQ8ERwQ;PLBfgIa8fyCFk  
  
#MSIgnite  
  
Chapters:  
0:00 - Introduction to Microsoft Perception and Agentic Security  
00:01:00 - Coldova Breach Story and the Need for Faster Cyber Defense  
00:03:24 - How Perception Uses AI Agents to Accelerate Security Response  
00:04:37 - Perception Architecture and Coordinated Blue Red Green Teams  
00:06:38 - SOC Investigation Demo with Automated Triage and Detection Coverage  
00:15:17 - Web Application Pen Testing and Automated Vulnerability Remediation  
00:24:43 - Multi-Agent Playbooks and AI Model Coordination Behind the Scenes  
00:27:19 - Threat Intelligence Workflow for Proactive Protection Against Onyx Sleet  
00:38:18 - General Availability Announcement and Future AI Security Expansion  
00:41:22 - Human Oversight, Customer Results, and Practical Adoption Guidance

## Transcript

### Introduction to Microsoft Perception and Agentic Security

**0:00** · Hello, everyone.

**0:02** · Welcome.

**0:04** · Okay, I think you can hear me, right?

**0:07** · All right.

**0:09** · I'm Corina Foerstein.

**0:11** · This is Naama Abendov, my colleague, and together we lead the product development of Project Perception, Microsoft Perception, our agentic security system.

**0:21** · Today, we'll talk about what Perception is, how it works, and how it revolutionizes cyber defense bringing a team of AI agents that help security teams turn intelligence into action faster so we can fight agents on the attacker side with agents on the defense side.

**0:44** · So let's start with a story.

**0:53** · Yes, clicker doesn't work.

**0:57** · I guess it's not connected.

### Coldova Breach Story and the Need for Faster Cyber Defense

**1:00** · All right, so it's 1.23 A.m.

**1:03** · in the morning on a Tuesday, not a Thursday, or a Thursday, if you like.

**1:08** · We're at Caldova, this fictional services company, financial services company.

**1:13** · And this is before Perception was born.

**1:16** · By the way, it's born today.

**1:18** · We are GA today.

**1:21** · Microsoft Defender detects signs of compromise on a finance server.

**1:26** · A few alerts are raised, an incident is created, but the SOC isn't aware because they are sleeping.

**1:34** · So it's the middle of the night, the incident goes into the queue, and it's waiting there.

**1:40** · But the attacker's AI-based system, on the other hand, is not waiting.

**1:50** · And the other thing is this attack actually didn't start at 1.23 A.m.

**1:55** · It started way before that.

**1:58** · So let's rewind.

**2:00** · If we look 30 days earlier, There was a report on this new threat named Onyx Sleet.

**2:07** · It was published and the intelligence was there, but no one had time to look into it.

**2:14** · Then 3 days ago, security scans revealed potential vulnerabilities in Coldova's environment.

**2:22** · But the team was overloaded.

**2:24** · They hadn't validated which were exploitable or were able to prioritize a fix.

**2:31** · At 1.23, as we said, malware was detected, but the analysts wouldn't review it until 9.04 in the morning when their shift started.

**2:42** · And so half an hour later, the attacker had already stolen Cordova's most sensitive finance data.

**2:50** · So the intelligence was there, the signals were there, Defender actually detected the threat.

**2:57** · The challenge wasn't lack of information.

**2:59** · It was turning that information into action fast enough.

**3:04** · And that's where agentic security comes in.

**3:08** · An AI system that's built on existing defenses to autonomously connect the dots, investigate, respond, and harden faster.

### How Perception Uses AI Agents to Accelerate Security Response

**3:24** · So attackers didn't outsmart Caldova, they outpaced it.

**3:27** · And that's the challenge that security teams face every day.

**3:31** · It's not lack of intelligence or tools, it's the speed and scale that's required to act on what they know, especially in this new era of AI-based attacks.

**3:42** · And so defenders really need to reinvent their tools and have new ways to defend.

**3:49** · And that's why we built Microsoft Perception.

**3:52** · Our agentic security system helps teams do several things.

**3:57** · First, move from incidents to answers, getting the right answers and next steps faster.

**4:04** · The second part is fixing and finding and fixing weaknesses before attackers do, so teams can get ahead of threats.

**4:14** · And the third is coordinate to outpace attackers, so a specialized agent operates, or specialized agents operate together on shared missions.

### Perception Architecture and Coordinated Blue Red Green Teams

**4:37** · So how do we do this?

**4:39** · Perception brings a new cyber stack with three layers, three major layers.

**4:44** · At the foundation at the bottom, you can see signals, sensors, and actuators across all workloads.

**4:51** · Those are provided by our security products and are the basis that gives agents visibility and the ability to act.

**4:59** · Next, on top of that is a context layer where we connect the security data and the intelligence so that agents can quickly and efficiently understand what's happening.

**5:12** · And on top of that, we have the agents' models and harness that power reasoning, investigation, and coordinated action.

**5:22** · Together, these layers enable agentic defenses at scale while keeping humans in control at all times.

**5:32** · So here's how it all comes together in an example of a continuous proactive protection workflow.

**5:39** · That's a long sentence, but think about it for a second.

**5:42** · Continuous proactive protection workflow.

**5:46** · What does that mean?

**5:47** · Imagine a security analyst shares a threat intelligence article and asks, are we protected?

**5:54** · Perception understands the request, builds a plan, and coordinates specialized agents across three teams.

**6:04** · A blue team analyzes the intelligence, investigates threats, and builds detections.

**6:10** · A red team tests those defenses, maps attack paths, and finds vulnerabilities.

**6:18** · And a green team tests defenses, prioritizes risks, prepares and deploys targeted fixes.

**6:27** · So together, these agents turn a single question into coordinated action across the security stack.

### SOC Investigation Demo with Automated Triage and Detection Coverage

**6:38** · Now, let's break it down into smaller pieces so we can understand what's going on here.

**6:43** · Let's start with the day-to-day challenge every SOC team faces.

**6:48** · An alert comes in, an incident shows up in the queue.

**6:52** · Is this a real threat?

**6:53** · What happened?

**6:54** · How far the attack spread?

**6:56** · And what can we do about it?

**6:58** · All these questions need answers.

**7:01** · And getting those answers can take time, especially when evidence spans multiple systems.

**7:08** · With perception, blue team agents automate and accelerate triage and investigation so analysts can move from incidents to response faster.

**7:20** · And so let's see how that works in perception.

**7:22** · Nama, show us.

**7:28** · I'll split.

**7:29** · I'll get it to you.

**7:32** · Take another chance at the clicker.

**7:34** · See if it's the first one.

**7:36** · No, it's this one.

**7:37** · All right.

**7:38** · No, I don't think the clicker is working.

**7:43** · Wait.

**7:45** · Yeah, we need.

**7:52** · Yeah, hold on.

**7:58** · Okay, there we go.

**8:00** · I will, do you want to.

**8:03** · I'll try.

**8:05** · Okay.

**8:06** · so here I am.

**8:07** · Let's start with our classic SOC workflow, triage, investigate, and respond.

**8:14** · As you can see, I am in Caldova.

**8:17** · I will also say that poor Dave Beyond the fact that he's our CVP and manages perception and getting us all the way to general availability, he's also a stock analyst in Caldova and he has all that list of incidents that is actually assigned to him.

**8:32** · So I want to start out with helping him a little bit.

**8:36** · And I want to make sure that I can, this is going to take him hours.

**8:42** · And so we can do much better than that and we can have perception automatically triggered to triage, investigate, detect, and respond to these incidents as they come in.

**8:54** · So I'm going to click.

**8:58** · You can drive from here.

**8:59** · Okay.

**9:00** · You can see it here.

**9:01** · Yeah.

**9:01** · I'm going to click basically.

**9:06** · I'm going to check this box, and I actually want to set up an automation rule.

**9:10** · so that every single new incident as it comes in is triggered and gets perception agents to go ahead and work for them.

**9:20** · This specific playbook that we have, and we'll see it also adds the additional layer of making sure that we have detection coverage.

**9:29** · So I'm going to choose all new incidents for the toggle.

**9:34** · And that will set up my agents to go to work.

**9:40** · And what I can actually see is that all of the new incidents as they're coming in have been triggered.

**9:47** · And now I have my perception agents that are getting to work on them.

**9:51** · I'm going to select one of them to take a look.

**9:56** · And what I can see, this one specifically is an incident that is also involving AWS and Okta accounts that have been compromised.

**10:06** · And this is an important piece to kind of call out, right?

**10:09** · Perception does not only work on your Defender data and on your Microsoft data.

**10:15** · We're also expanding it to work on every data every data source that you also have with ISOC, with Sentinel.

**10:25** · We are starting out with AWS, Okta and Salesforce, and we will be expanding to additional ones in the future.

**10:34** · And I see that they've already gone to work.

**10:37** · I see that they've already done the triage and now moving on with the investigation.

**10:42** · And I want to take a look and see actually what the agents are doing.

**10:48** · So I can go deeper here.

**10:49** · I see that the attack investigation agent is working and looking at the different gaps beyond the investigation of actually understanding the scope of what happened in this attack.

**11:00** · It also identifies gaps that we have in the detections and missing coverage that we have today.

**11:06** · And it's going to hand it off to the detection authoring agent to actually help me close the loop.

**11:12** · And basically, what I can see is I have a potential gap in coverage for AWS activities.

**11:19** · I have a gap in Okta.

**11:22** · Traditionally, what would happen in this case, I would need to hand this off to a detection engineer, someone else in the team that is not the SOC analyst, and it would fill in, go into their work queue, and it could take me even days to actually close this gap and make sure that I'm protected in the future.

**11:41** · But with the agents, with a single click, I can make the agents, the agents themselves can communicate and talk together and I can help close the gap after the investigation to ensure that I have coverage in the future.

**11:55** · Let's take a look at the detection report itself.

**12:01** · And what I'm looking here is that the detection, again, the detection authoring agent, I got the specific gaps for AWS and for Okta from the investigation agent that triggered it and is now crafting dedicated custom detection rules specifically for my environment and specifically for the gaps that have been identified.

**12:24** · So the context from what the investigation agent has done, passed on over to the detection authoring agent so they can actually work in compound and in coordination between them.

**12:39** · Assuming I'm actually satisfied with this report, the detection authoring agent will not automatically push this into my environment.

**12:48** · This is a sensitive action.

**12:49** · There are implications to custom detections being added, right?

**12:55** · If they have low SNR for example, it could mean that my queue is now loaded with things that I don't want to look at.

**13:03** · And so the detection authoring agent will leave the control to me as the user.

**13:08** · I am the human in control here to make sure that I can review the specific detections that were created, approve them before they actually go ahead and get into the system.

**13:19** · So in this case, I'm actually happy with what they did.

**13:22** · I'm going to click submit.

**13:25** · And I can see what the detections themselves are.

**13:29** · This is, as we mentioned, this is the type of thing that a high level security practitioner like a detection engineer would need to do.

**13:37** · And it could take quite a while to actually make those connections between users that are doing this.

**13:43** · But now with a single click, I can do both the investigation and the coverage in one workflow with the agents.

**13:53** · I'll hand it off back to Corina now.

**13:56** · So just what we can see here now is a representation of the change in detection coverage between the before and after that the agent identified when investigating these incidents and added detection form.

**14:13** · All right.

**14:14** · Let's go on to.

**14:23** · Click through it.

**14:25** · Yeah, we're good.

**14:26** · So think back to Caldova at 1.23 A.m.

**14:31** · Instead of waiting hours for an analyst to pick up, right, perception can automatically trigger triage and investigation.

**14:39** · gathering evidence and connecting the dots before the analyst came in.

**14:45** · That work that could take hours of manual effort now is moved forward in minutes.

**14:52** · And it doesn't stop as investigation, as you saw.

**14:54** · Perception also identified detection gaps and built new detections to strengthen the defenses.

**15:01** · And the result is analyst focus on decisions not starting from scratch and not doing the grunt work.

**15:08** · Perception helps the teams scale investigations today while strengthening defenses for tomorrow.

### Web Application Pen Testing and Automated Vulnerability Remediation

**15:17** · So that was reacting to threats.

**15:20** · But what we really want to do is we want to get ahead of them.

**15:23** · We want always to be a step ahead proactively.

**15:26** · So how do we do that?

**15:28** · Instead of just responding, what if we prioritized and fixed validated weaknesses before attackers exploit them?

**15:38** · The challenge usually is knowing which ones actually pose the greatest risk, because there's a lot of them always.

**15:47** · And we need to identify the ones that are most important to fix.

**15:51** · With perception, red and green agents help collaborate and help uncover exploitable weaknesses, prioritizing what matters and accelerating the remediation.

**16:04** · So let's see this scenario in action, starting with web applications.

**16:13** · So we're going to take a look right now.

**16:16** · The next demo that we're going to see is going to show how we take our new now in public preview web app pen test agent that can actually go ahead and simulate an attack, a stress test, basically our web applications and how from there it can actually hand it off to a green agent that can take actions and actually remediate, find and remediate the vulnerabilities that we've seen in the, that have been exposed or been covered from the web app pen test.

**16:55** · So I'm going to choose my playbook.

**16:57** · This is Protect Web App.

**16:58** · That is a combination of just those exact agents.

**17:06** · And I'm going to start out with choosing which application I want to do basically pen testing against.

**17:18** · This is an interesting point I want to call out.

**17:20** · We don't have it here.

**17:22** · We also have validations as part of the configuration of the web app agent.

**17:28** · We need to It will not pen test every single web app that's important.

**17:36** · You should only be pen testing your own applications.

**17:41** · And so we actually have the configuration and the validation in place to make sure in terms of DNS that you actually own that specific web application.

**17:52** · So I'm going to choose one that I actually own.

**17:57** · And I am good to go and I want to start letting it run.

**18:02** · So I'm going to start the session.

**18:06** · And in this case, beyond the green agents, we also have MDash that had already worked and actually scanned the relevant code repo that is the one that is basically this web application.

**18:20** · And I can see the findings, the web app pen test can actually read the findings from M-dash, and it really helps narrow down and kind of pinpoint to the specific vulnerabilities that I want to validate.

**18:34** · But M-dash, and as we all know, code is probably, most of the time is not clean, and it could actually produce a very, very long list of vulnerabilities.

**18:44** · I am not sure from which of these I actually want to go ahead, which ones are the most top priorities for me to validate.

**18:52** · What the web pen test does, it takes those vulnerabilities, the list of vulnerabilities, and actually validates that they are exploitable.

**19:01** · And that gives me a really, really good list of things that I need to be able to prioritize.

**19:08** · And here, basically, it created the plan itself.

**19:14** · And again, since pen testing is a sensitive action, it's going to ask me for an approval for the plan before it actually goes ahead and runs.

**19:23** · So I'm going to approve the plan.

**19:25** · And now it's getting to work.

**19:28** · And what we can see is it's attacking the web application outside in the same way that a real attacker would actually do.

**19:37** · this safely, we will do no harm while we do, but we will provide the evidence of what the web app pentest was able to achieve, including in some cases, we have screenshots of the web app and what it can actually do so that you have the proof and the evidence to really understand what is exploitable and what is actually accessible from the outside.

**20:03** · And what I can also see that it narrowed down 48 vulnerabilities that were listed by M-dash to three specific ones, including SQL injection and cross-scripting, cross-site scripting, to the ones that it actually was able to verify that they are exploitable.

**20:21** · And this helps me a lot because from the list, sometimes it's 48, it could also be 100 or hundreds of them.

**20:28** · It provides me a very, very curated list of things that I can that are exploitable that I can now take on with my teams and with my remediation agents and my risk reduction agents to actually close these vulnerabilities.

**20:43** · So I will continue.

**20:47** · Go ahead and close.

**20:48** · Cool.

**20:49** · So now I understand what I actually need to fix.

**20:52** · Let's see how I actually hand it off to my developers so that they actually can do the code remediation.

**20:59** · I'm going to approve it to actually draft the PRs for this.

**21:05** · And basically just like that, now my risk reduction agent is also working together with GitHub to create PRs for these fixes.

**21:16** · It will not submit it.

**21:17** · We'll see it in a sec.

**21:18** · But it basically sends it out to a coding agent to build the fixes.

**21:24** · and then pushes them out.

**21:27** · And here is a session overview of what it actually found, all the vulnerabilities that it assessed, everything that it decided or kind of found as exploitable, and in addition, the remediation plan of what it proposed to do or what we kind of set it out to do, including the code fixes.

**21:46** · I'll give you just a sneak peek in how it actually looks in GitHub.

**21:51** · from that perspective.

**21:52** · Here we go.

**21:53** · The same fixes that the risk reduction agent created, the same PRs that it created, will show up for the developer that actually owns the web application with all of the information, the richness of information to understand what actually happened, why this code fix is critical, so that they can go ahead and actually approve it and help us in combination.

**22:17** · This is more than just security teams.

**22:18** · We're now to develop our teams so that we can actually all work as a team to close these gaps and make sure that our web applications are safe.

**22:32** · All right.

**22:33** · Lots of work for the developer there to now go fix all this stuff.

**22:38** · Yes, they need to approve.

**22:40** · All right.

**22:44** · Let's think back to Coldova.

**22:48** · Now back three days before the attack, potential vulnerabilities were already visible.

**22:55** · But like we said, the team was overwhelmed.

**22:57** · They could not figure out which ones to fix and did not fix any of them.

**23:01** · And that's why they got actually attacked.

**23:03** · So with AI, accelerating coding and tools like with AI accelerating.

**23:11** · And with tools like M-dash, that are going deep in code to find issues, we actually see more vulnerabilities being discovered by far than ever before.

**23:25** · And that means there's also a lot more to fix than before, or a lot more that we now know needs to be fixed.

**23:33** · But look at what we just saw, right?

**23:34** · We went from dozens of potential vulnerabilities found by these tools to three that were validated in production and prioritized for their risk, right?

**23:46** · So not just vulnerabilities that might exist, but weaknesses that were proven exploitable by the pen test agent in the production environment.

**23:59** · So that's what's important, right?

**24:01** · Fixing everything takes time and resources, and perception helps teams focus on what matters most.

**24:10** · By bringing together M- findings, penetration testing, and posture prioritization, teams can identify the highest impact fixes and put protective mitigations in place as well until the code fixes are being developed.

**24:26** · So the outcome is continuous sorting through vulnerabilities, clear priorities, and a fast automated path to reducing the exposure that we have all the way in code.

### Multi-Agent Playbooks and AI Model Coordination Behind the Scenes

**24:43** · So we've now seen perception in two very different scenarios.

**24:47** · Let's take a quick look at what happens behind the scenes.

**24:51** · A perception playbook represents a complex multi-agent job to be done.

**24:57** · Think about it as a team of security experts that are coming together to solve a complex task.

**25:07** · It starts with a security objective.

**25:10** · Whether an analyst kicks in, whether an analyst can kick it off manually, or it can be triggered by an event automatically.

**25:23** · Perception then plans and coordinates the agents needed to accomplish this task.

**25:28** · And they can be red, blue-green, or any kind of combination between these teams.

**25:33** · And here's what's important.

**25:35** · The agents can share context The output or findings of one of the agents can go in as input to the other and inform it.

**25:45** · So then when the analyst does not have to, like this is all hands off.

**25:50** · All of it is grounded in security data with the analyst being able to guide, review, and approve when there's critical decisions that need to be made.

**26:00** · But there's another important piece to how these agents work.

**26:04** · and that is the models that are powering them.

**26:09** · It's important to understand that not every security task needs the same kind of AI reasoning.

**26:15** · Investigating an attack or testing a vulnerability or prioritizing remediation are very different jobs, just like people on the security team who have different expertise.

**26:27** · So rather than assuming one model is best for everything, We continuously evaluate candidate models against the specific work that each agent needs to perform.

**26:40** · That includes measuring things like quality of the results against cost and latency.

**26:47** · And we pick the best models that optimize for these parameters for each task.

**26:54** · So specialized expertise isn't just about the agents themselves, but also about the intelligence that's powering them.

**27:03** · We've seen how perception helps SOC teams investigate and respond to threats.

**27:08** · And we saw posture teams validate weaknesses and fix or mitigate risk.

**27:14** · So now let's bring these capabilities together.

### Threat Intelligence Workflow for Proactive Protection Against Onyx Sleet

**27:19** · Think back to Coldova.

**27:20** · We're going further back in time to that first milestone 30 days before the attack.

**27:26** · A new threat intelligence showed up, but the team didn't have time and didn't act on it.

**27:33** · What if that threat intelligence could become the starting point for an autonomous, coordinated, agentic defense plan, connecting threat analysis, detection, and risk reduction together in one flow?

**27:48** · So let's see how we proactively protect against the threat.

**28:01** · Okay.

**28:03** · Third.

**28:06** · Third one.

**28:09** · No, hold on a second.

**28:11** · Okay, here we are.

**28:17** · There we go.

**28:18** · You want to drive from here.

**28:20** · I can try.

**28:21** · Okay, so this is my starting point, T minus 30 days.

**28:25** · There's actually a new TI article that dropped within Microsoft Threat Intelligence.

**28:31** · And my starting point is actually my CISO coming up to me and asking me, are we protected from this?

**28:37** · Is this relevant to us?

**28:40** · So I am going to start and I'm going to ask perception.

**28:44** · Am I protected from Onyx sleet?

**28:48** · And normally, as we called out, this could take hours and days of investigation, piecing together information, threat intelligence, understanding, extracting what's there in the article, understanding the IOCs, the TTPs, all the different techniques that the analyst, that the attacker can take, and then understanding how that actually translates into my environment, into our network, and where are we exposed, where do we have coverage gaps, and so on.

**29:18** · And I want to show you what Perception is actually going to do.

**29:22** · So I can start this out, we've seen this, I can start out with choosing the playbook.

**29:26** · I can also ask Perception to describe my intent, and it will choose the right playbook for me.

**29:31** · In this case, it is protect against a threat.

**29:34** · And it will also recommend the right TI article for the job.

**29:40** · We are also going to be announcing in public preview also support for external TI articles with the threat intelligence agent.

**29:49** · So you'll also get to bring in information that is not necessarily existing today in the Defender system.

**29:58** · So I'm going to choose that one.

**30:00** · And I found, as I mentioned, the right playbook to address my client.

**30:04** · It added on a fleet.

**30:06** · And I want to start the session.

**30:11** · So with a click of a button, my team of agents is ready to go and getting to work.

**30:19** · And as we called out, These are the agents represents the different roles that we have in the security teams and sometimes beyond, especially as we get to green agents that take remediation actions.

**30:32** · And they also represent the playbooks themselves, represent a specific outcome, specific job to be done that we want to do together.

**30:40** · In this case, I want to make sure that all of my agents are working together to make sure that I'm protected from this specific threat.

**30:49** · And this all starts with the TI agent that goes ahead and analyzes the article itself.

**30:57** · Let's take a look and see what that looks like.

**31:00** · So the agents are doing the work.

**31:04** · They surface to meet the decisions, the information, the decisions that I need to be able to make the right call and tell the agents what to do further or actions that I want to take on beyond what the agents have done.

**31:18** · So I can see that the TI agent has already extracted the key artifacts and they hand it off to the additional agents in the playbook.

**31:30** · This is also an important point to kind of call out.

**31:34** · These are the same agents and we'll see them same agents that were also in different demos, but the work that they're doing is very much based on context and the input of what they are getting.

**31:47** · I can have a detection authoring agent, for example, helping me ensure coverage gaps or detection gaps are covered based on an incident that I have investigated.

**32:02** · I can also ask it based on a TI article and the different IOCs and TTPs that the agent extracted.

**32:10** · It could also analyze do I have gaps to make sure that I don't have incidents or that I'm able to detect these in the future.

**32:17** · So that's the reactive versus proactive.

**32:20** · Exactly.

**32:22** · So in this case, one of the agents, after the TI agent has gone off and sent all of the information and all of its output over to the other agents, I can see that my recon agent that probes my system and finds the relevant attack paths that are relevant to this specific threat actor making me vulnerable, it's actually asking for my permission to be able to scan a production asset.

**32:50** · So I'm going to approve that for it.

**32:56** · And I see now that it flagged an interesting web application that we've seen in this case.

**33:05** · And it hands it off conditionally to the web app pen test.

**33:11** · So we can see that all of the agents are working together in the context of what I've asked them to do.

**33:19** · I'm going to...

**33:20** · This is now our TI agent that hands off with context.

**33:25** · to the web application pen test agent that we saw before.

**33:28** · Exactly, to the recon, then to the web app.

**33:31** · So I'm going to jump quickly through this because we actually already talked about this.

**33:35** · In this case as well, N-Dash has scanned it and we have the findings.

**33:40** · It is all combined together to make sure that the web app pen test is testing for exactly the things that we want to make sure are here.

**33:49** · It's not generally testing the web application in this case.

**33:53** · It is specifically going to be testing for the relevant findings and for the relevant vulnerabilities and TTPs that are used by that specific threat actor.

**34:04** · I'll jump through it as we can see.

**34:11** · The next thing that actually happens, as we called out, is the detection authoring agent.

**34:16** · Again, in this case, it is not pulling up general recommendations.

**34:22** · It is going to provide me with recommendations and custom detection rules that are tailored specifically to my environment and in the context of this specific threat actor.

**34:40** · And all of this happens even before I took actions that I know are many times much harder to achieve, which are remediation actions and closing fixtures.

**34:52** · Even before that, I can make sure that from a detection perspective, I am covered in case this attacker comes into my network, I will be able to detect it.

**35:03** · So let's get on and talk a little bit about what we do from posture.

**35:08** · How do we proactively make sure that the environment is hardened?

**35:12** · Again, in many cases, I have hundreds, if not thousands of recommendations in my list for recommendations, security recommendations for configuration, misconfigurations, vulnerabilities, and so on.

**35:25** · It is very hard to prioritize this list.

**35:28** · And this is basically, things that agents can actually do.

**35:32** · They help curate and they help reason over very, very long lists and produce much more accurated and curated lists, prioritized lists of items that are actionable and relevant to what it is that we're trying to do.

**35:49** · So I'm going to help it continue and remediate the risk.

**35:53** · In this case, it will form a remediation plan for me.

**35:59** · I can take a look and see what it is that they're actually proposing, review it, decide if I want to go through with it, yes or no.

**36:07** · And similar to what we've seen before, one of the actions is from the web app to actually provide a code fix in GitHub so that we can close proactively.

**36:21** · I can go ahead and edit it and so on or send it off to the developer to do as we've seen.

**36:35** · And that is just the final report of everything.

**36:42** · At the end, I get a full report of what all of the agents have done, what they have actually, what they achieved, have they achieved the outcome, what are the different artifacts.

**36:52** · I can go ahead and take this back to my CISO and provide a very detailed report of what we have done, are we protected, what were the gaps that we found, and what have we actually done to improve our coverage, detection coverage, and also our posture hardening?

**37:14** · All right.

**37:15** · So one sec.

**37:19** · Okay, so what did we see here?

**37:22** · Let's summarize that.

**37:26** · Okay, so what did we actually see, right?

**37:30** · We saw in this case a single question for coming in from my CISO could be, are we actually protected from this threat?

**37:40** · And we saw the agents working together in combination and in coordination to help me answer that specific question and actually also identify and take the right actions for me to be able to improve my detection coverage and my posture and they're all working in coordination.

**38:01** · This thing usually could take us as we called out, it could be days to weeks in some cases and we are now providing answers and improving our security within hours.

### General Availability Announcement and Future AI Security Expansion

**38:18** · Let's kind of summarize from all the demos and kind of just to recap what are those agents and what are the playbooks that we are announcing as generally available today.

**38:30** · We have six different agents that we are announcing general availability today that work across blue-green, and red teams.

**38:44** · And we have predefined playbooks that we have described that are able to achieve very, very common and high value jobs to be done for our security teams.

**39:03** · Many teams can also already go ahead and put this to work today.

**39:08** · And we are actually continuing to expand in terms of the capabilities.

**39:16** · So we are extending perception with more agents and with more scenarios and use cases that we're able to provide.

**39:25** · We're also announcing in public preview proactive security with web app pen test that we saw today that can validate exploitable, which weaknesses are exploitable and help us prioritize and take action for these fixes with the risk reduction agent that can help reduce the exposure risk.

**39:52** · And looking ahead, we are bringing perception to a new challenge, which is securing AI agents that are operating inside.

**40:04** · If you've seen the insider AI risk sessions, this is exactly what we're working on.

**40:11** · And the direction is very, very clear.

**40:14** · From responding to threats, we want to move to a state where the agents and perception can help you be much more proactive and have continuous protection to reduce exposure and to secure your next generation of AI-powered environments.

**40:38** · So just to kind of stop for a second and think about that end-to-end protect against the threat workflow that we just saw, I just want you to imagine how that happens today in your organizations.

**40:52** · That's probably a process that happens every once in a while, maybe once every six months, a year even, where you bring in maybe a set of experts to do an assessment, a pen test team to try to attack the environment, then go and take the learnings and get them to the different teams to do the fixes and the additional detections.

**41:17** · It's a lot of people, a long process, very heavy, very costly.

### Human Oversight, Customer Results, and Practical Adoption Guidance

**41:22** · can do that with just AI agents collaborating.

**41:26** · So I think that's, we're very proud of that.

**41:30** · Now, when you have these agents working together at scale, there is an important question.

**41:37** · How do you stay in control?

**41:39** · With perception, autonomy doesn't mean giving up oversight.

**41:43** · So a couple important things to point out here.

**41:47** · Agents can carry work independently.

**41:50** · And we want them to become more and more autonomous.

**41:53** · But you have the control to decide at critical points when there's critical actions, when you want to have them manually reviewed and approved, and when you want to let the agents go ahead and operate.

**42:07** · You can see here, an agent can prepare to run a penetration test, but it waits for an authorized person to approve before proceeding.

**42:16** · Every action is logged and auditable, and agents operate under unique agent IDs.

**42:25** · These are special identities.

**42:27** · They're not operating under the human identities.

**42:30** · They have their own identities, so you can track them and control them with least privileged access.

**42:35** · That means every agent, every expert agent that you saw only gets the permissions that it requires for its specific task and nothing else.

**42:45** · So teams can get the speed of autonomous agents, but have the visibility permissions and control that we need.

**42:55** · Lastly, bringing this together, and what it means to security teams.

**43:02** · We can operate faster, less time piecing together evidence and faster answers when threats emerge.

**43:10** · We can go broader, more incidents that usually would just stay there in the queue, not touched.

**43:16** · Now every incident, every alert is triaged, investigated, and more security actually is moving forward.

**43:23** · Earlier, that means everything is analyzed and found earlier, finding exploitable weaknesses and fixing and prioritizing them before an attacker actually takes advantage.

**43:35** · And the control that we mentioned before.

**43:40** · You can go ahead.

**43:43** · And this isn't just what we've shown in demos.

**43:46** · We already have a pretty extensive preview program that has been running for a few months.

**43:51** · We have actual customers who have been running this nationwide, for example, has been working closely with us on perception to test these scenarios and work that previously took them four weeks of threat intelligence analysis can now be done in just four hours is what they report.

**44:10** · That's time that their security teams can now spend on acting on intelligence instead of manually working through it.

**44:17** · And just as important, their team stays in control.

**44:20** · As we said, agents handle the analysis while the experts review findings and make decisions.

**44:26** · So this is what it looks like in practice, in reality, when agentic security moves from possibility to real world impact.

**44:36** · And so before we wrap up, one more second to say what we want to leave you with three practical ways to start putting perception to work today.

**44:46** · First, and the basics, turn on automatic triage and investigation.

**44:51** · Just do it.

**44:52** · That's simple.

**44:54** · Think about the incidents that come in overnight.

**44:57** · or in between those shifts, the load that's on your security teams, instead of waiting for someone to pick that up and leave a lot behind, perception can already be triaging, investigating, gathering evidence.

**45:09** · And when the analyst comes in the morning, they only need to look at the very top of the most valuable findings, not a queue of untouched incidents.

**45:20** · Second, run your code scanners and find vulnerabilities and run your web app pen test agent against those to validate what's actually exploitable in production.

**45:35** · There's no shortage of vulnerabilities to fix and the challenge is nowhere where to start.

**45:41** · We encourage you to use perception to validate and fix.

**45:46** · validate and fix.

**45:47** · And 3rd is when you can go to that big multi-agent continuous workflow of proactive protection, put the threat intelligence to work.

**46:02** · When a relevant threat report comes in, you can have your protection loop trigger automatically or on demand to scan the environment, assess it, identify detection gaps, prioritize and strengthen the defenses.

**46:15** · So you don't have to do everything at once.

**46:18** · Start with a high value workflow, see the results, and then expand from there.

**46:23** · The goal is to keep security work moving, even when your team is focusing elsewhere.

**46:29** · With that, we thank you for joining us, and we're excited to see what perception will do for you.

**46:35** · Thank you very much.