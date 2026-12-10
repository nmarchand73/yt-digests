---
title: "17 agents, one SDLC: How Levi Strauss reimagined development on GitHub"
source: "https://www.youtube.com/watch?v=-GpxKKgoWWg"
author:
  - "[[GitHub]]"
published: 2026-11-08
created: 2026-12-08
description: "Levi Strauss & Co. built an enterprise multi-agent software development lifecycle on GitHub Copilot's custom agents platform. In this GitHub Universe 2026 session, Jenny Patchen, Sr. Director at Levi"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=-GpxKKgoWWg)

Levi Strauss & Co. built an enterprise multi-agent software development lifecycle on GitHub Copilot's custom agents platform. In this GitHub Universe 2026 session, Jenny Patchen, Sr. Director at Levi Strauss & Co., reveals how seventeen specialized AI agents handle requirements, spec generation, automated testing, security scanning, accessibility validation, and deployment connected to Jira, Confluence, and New Relic through Model Context Protocol (MCP). Every pull request is reviewed by 5 to 11 independent agents that automatically fix issues and commit back to the branch, while retaining strict human approval gates. Explore the enterprise architecture, lessons learned, and practical blueprints for adopting a multi-agent SDLC across your organization.  
  
Speaker:  
Jenny Patchen, Sr. Director, Shared Platforms & Services, Levi Strauss & Co.  
  
Watch more videos from GitHub Universe 2026: https://www.youtube.com/watch?v=AArI948SDz8&list=PLENrlACZ7mnU  
  
— CHAPTERS —  
  
00:00 Introduction to Levi Strauss & Co.  
01:14 Reimagining the back pocket app SDLC  
02:59 Defining success and objectives  
04:22 Rewiring the process  
09:46 Enterprise multi-agent architecture  
16:44 Enforcing standards and quality gates  
19:47 Internal marketplace and reusability  
20:32 Change management and team adoption  
24:56 Measuring impact and lessons learned  
29:11 Conclusion and future outlook  
  
#GitHubUniverse #GitHubCopilot #AIAgents  
  
Stay up-to-date on all things GitHub by connecting with us:  
  
YouTube: https://gh.io/subgithub  
Blog: https://github.blog  
X: https://twitter.com/github  
LinkedIn: https://linkedin.com/company/github  
Insider newsletter: https://resources.github.com/newsletter/  
Instagram: https://www.instagram.com/github  
TikTok: https://www.tiktok.com/@github  
  
About GitHub  
It’s where over 180 million developers create, share, and ship the best code possible. It’s a place for anyone, from anywhere, to build anything—it’s where the world builds software. https://github.com

## Transcript

### Introduction to Levi Strauss & Co.

**0:03** · Please welcome Jenny Patchen.

**0:14** · Hi everyone, I'm Jenny Patchen.

**0:16** · I'm so excited to see you here today at Universe.

**0:19** · Thanks for joining for my talk.

**0:21** · So I'd like to start with a little story that you may not have heard.

**0:27** · Economist Paul David identified that when electricity first came to factories, nothing changed.

**0:35** · The factory floor stayed the same.

**0:38** · The workflows stayed the same, and productivity unfortunately also stayed the same.

**0:45** · They took the old steam motors and they replaced it with the electrical motors and they called it a day.

**0:53** · It actually took decades for productivity to surge.

**0:58** · And the reason why that happened is because they finally reimagined how the factories should work with electricity.

**1:06** · And I think that's where we are today with agents.

**1:09** · It's the same old factory and a new motor.

**1:13** · I'm from Levi Strauss and Company, and I'm excited to talk to you about how we've reimagined development on GitHub.

### Reimagining the back pocket app SDLC

**1:24** · Back pocket is our app for store stylists.

**1:27** · It's what they use on the floor to help support our fans who are shopping.

**1:33** · It provides capabilities like Endless Aisle.

**1:36** · So on the left hand side here, you can see the current state map.

**1:43** · This was the beginning of our SDLC before we got started.

**1:47** · And all of those post-it notes, you see, those are all pain points.

**1:52** · So we had a lot of opportunities.

**1:53** · We wanted to improve through the process.

**1:57** · What you see on the right hand side is the new back pocket app launching in Southeast Asia to support our stylists and fans there.

**2:07** · This talk is about the journey from the first picture to the second, which took us about two and a half months.

**2:15** · Now that sounds fast, but how fast is it actually?

**2:23** · 72%. The Legacy Back Pocket app took us nine months to build.

**2:30** · The new version, as I mentioned, took us two and a half, which was a huge improvement.

**2:35** · But we didn't set out to redesign this SDLC for its own sake.

**2:41** · We wanted to make sure that a stylist working on the floor had a better tool in months, not years, and a fan that stylist was supporting was having a better experience in months, not years.

**2:56** · So how did we get started?

**2:58** · First and foremost, we started from our definition of success and we worked backwards.

### Defining success and objectives

**3:05** · Faster speed to value was one of the first outcomes we knew we wanted to achieve.

**3:10** · You saw our post-it notes prior.

**3:12** · I'll show you a little bit more as we move forward.

**3:15** · But we knew that there were inefficiencies in the process.

**3:18** · Although the team was passionate and hard working, we knew that there was a lot more we could do to improve, and we thought agents could help us.

**3:29** · Higher quality. So of course, automated testing.

**3:33** · We knew we could drive improvements there.

**3:36** · We also knew that spec driven development could help us reduce ambiguity by shifting some of those conversations to the left, all of which would help reduce any impact on production and also drive improvements in rework.

**3:53** · Last. We wanted standards built in, not bolted on.

**3:57** · Our team has done a ton of work in terms of activating standards across the organization and defining what good looks like for observability, accessibility, security, and other key areas. But all of that only works if an engineer always remembers to apply it.

**4:13** · We wanted to make the right path, the easy path, and to streamline that for our team.

**4:21** · So we're going to talk about this in three pieces today.

### Rewiring the process

**4:24** · First rewiring the process, then about the platform and last, how we bring it all together.

**4:30** · But let's start with process.

**4:32** · Since this is the part that most AI talks skip.

**4:37** · So we started in one room together for three days with our workshop.

**4:43** · And I know you see a few laptops there, but for the most part they really were down.

**4:47** · And we were focused in terms of ideating on paper.

**4:51** · And we started with all key members of the team product engineering, developer velocity, quality engineering.

**4:58** · Our principle for AI.

**5:01** · And we sat and we worked.

**5:03** · Day one was really focused in terms of that current state map.

**5:07** · Day two was focused in terms of our future state vision and the outcomes we wanted to achieve.

**5:13** · And day three was all of the enablers that we needed to put together to get to the start, to the finish, and achieve what we knew we wanted to.

**5:24** · In a moment, I'm going to show you our current state map redrawn.

**5:28** · There's four sections.

**5:34** · First plan. Next build.

**5:38** · Then verify and release.

**5:41** · And you can see here there's quite a lot of steps.

**5:44** · There's 12 handoffs over six roles.

**5:47** · And this process often took months end to end for the team to do.

**5:51** · And there were really two long poles in the tent.

**5:54** · First writing the user story and second, QA and regression.

**6:00** · Writing the user story often took 2 to 4 weeks and again, sometimes months, depending on all of the cross dependencies and cross coordination that had to happen across the organization.

**6:12** · QE and regression. That usually took three weeks and it always happened at the end of the process.

**6:18** · Introducing friction and rework.

**6:21** · And what you can see here is that a lot of this process is really focused on waiting.

**6:27** · And so this changed the question we asked ourselves, which then wasn't how do we make humans work faster?

**6:33** · But instead, how do we stop the waiting?

**6:37** · And we knew agents could help us do that.

**6:39** · And once we could see all of this, we could truly start redesigning the process.

**6:47** · So one of our key tenants was always agents start on execution and humans make the decision.

**6:54** · And what you see here is a revised McKinsey model.

**6:58** · Now, all of the steps that you just saw on the preceding slide, those were all became mapped to outcomes.

**7:05** · Now a step as an example would be rights requirements.

**7:09** · An outcome would be the requirements are clear, cross-functional and aligned.

**7:16** · So you have your first box and you move to the left.

**7:20** · So AI does then becomes your next column and your next cell to fill out.

**7:25** · And that's things like synthesizes, drafts, implements, and monitors, areas where we know agents are going to be the strongest and that they can help take a lot of that lift off the team for activities that really don't warrant the judgment of a human being.

**7:41** · Next, we have human does and this is areas like adds context.

**7:45** · Judges manages stakeholders all of the areas where critical thinking, taste, judgment. They all come to the forefront as skills that humans really bring to the table. And last, we had humans decide, approves, rejects, works with, approves, rejects and escalates.

**8:05** · And this was one of our most important decisions was splitting human decides from human does for the reason that it always kept the accountability with the human. And that was very clear.

**8:15** · The human always remains in the driver's seat.

**8:21** · So next we're going to walk through one example of this, of what requirements looks like.

**8:28** · So as we talked about, requirements are clear, aligned and cross-functional.

**8:35** · What AI does, if you look at the example of requirements is writes testable requirements, captures dependencies.

**8:43** · What the human does brings the ideas.

**8:47** · Audits what the agent wrote.

**8:51** · And what the human does is prioritizes.

**8:53** · Approves the requirements that AI does sell is what becomes our requirements agent.

**9:00** · So let's start breaking that apart in more detail.

**9:06** · There's really five things you have to be able to answer before you start building agents.

**9:11** · So let's talk through those first.

**9:14** · And continuing with our example of the requirements agent.

**9:18** · That would be the trigger which here would be a feature requests arrives.

**9:22** · The input would be the request the ticket.

**9:25** · Our spec template the action writes testable requirements asks when ambiguous the output clear testable requirements the whole team can build towards and the hand off a human merges the spec approval PR.

**9:45** · Now let's get into the nuts and bolts of the platform.

### Enterprise multi-agent architecture

**9:51** · It wouldn't be an engineering conversation if we didn't have one architecture diagram. So here's what we built.

**9:58** · You can see on the left hand side where developers work.

**10:01** · And it was important to us to really start in the tools our engineering team was already using.

**10:07** · So this was tools like GitHub, Copilot CLI, VS Code.

**10:15** · We had the orchestration agent routing work across the team, and the team of agents was really the 17 specialist agents, the requirements agent who, of course, draft specs from the ticket, the observability agent who instruments and investigates, the testing agent who writes and runs the tests.

**10:38** · But there were 14 more that we incorporated in areas like security and accessibility.

**10:47** · We also had our MC, and these were the tools that our team was already using.

**10:52** · So the requirements agent is of course using Jira as the record of work.

**10:57** · The observability agent is using New Relic for telemetry and alerts.

**11:02** · The testing agent is using playwright to drive the browser for their tests, and we had more such as GitHub, context seven and Figma.

**11:10** · And importantly, when these systems change out, we change the connection.

**11:15** · We don't change the agent.

**11:19** · Copilot cloud agent acts as the engine for all of these agents because they're fundamentally specialized Prompts that run on Copilot cloud agent and underpinning everything.

**11:33** · We had skills in place to help drive reusability of our standards and best practices.

**11:42** · So this may already look very familiar to many of you.

**11:47** · But let's walk through it.

**11:48** · So we're all working off a common understanding.

**11:51** · And an agent of course is really just a markdown file.

**11:54** · And you can see an example here of the requirements agent we've been following throughout our conversation.

**12:00** · And there's a short header saying what the agent is, plus plain text instructions.

**12:05** · And that plain text instructions is really important because it means anyone on the team can read this, anyone on the team can understand it, and anyone can also provide recommendations on how to improve it.

**12:19** · And of course, everything that's here says very clearly what the agent is, what it can do, and what it can't do.

**12:28** · All of our agents are in the agent's folder on the GitHub repo, and that means it's automatically in every repo because it's at the organizational level with zero setup.

**12:42** · We manage our agent changes like data, like code changes, with all of them going through a PR.

**12:48** · They're all reviewed, versioned and auditable, and it's the same profile on github.com. Copilot CLI, CLI and VS Code.

**13:00** · And you can also see here the MCP Servers are declared in the profile.

**13:04** · There's Jira and Confluence as tools with this agent can use.

**13:09** · Now an agent on its own is great, but where they really start to become powerful is when you chain them together in your workflow.

**13:18** · Now, if you're looking at this slide, agents are the purple line, humans are the white box, and our signals are in orange.

**13:27** · So first, starting with the requirements agent, which of course, as we've talked about is kicking off our requirements spec and test.

**13:34** · And we've done this and we've been using ears for our requirements, which is easy approach to requirement syntax that helps make tests very straightforward.

**13:45** · And it's one thing I also want to call out here is we really encouraged our agents to ask when anything was ambiguous, and they needed further guidance because it stopped rework later in the process.

**13:58** · Once this agent kicks this off, it goes to the human to approve the spec PR it then goes once they approve it and the spec is merged to the Copilot cloud agent to kick off the build and open that PR.

**14:14** · After that, it goes to the specialists and if this is.

**14:20** · These are often optional.

**14:21** · We don't run all 17 specialists every single time.

**14:26** · Then it goes to the quality gates and they always run and they always run in this order, which is Tess accessibility Performance, code review and security.

**14:36** · And importantly, security always runs last so that it sees all of the changes that every other agent has made in the process.

**14:46** · Then it goes to the observability agent who instruments and makes sure that everything is in line so that we have full visibility in New Relic.

**14:54** · Once this code is deployed, we have a deployment agent, which is optional and makes recommendations to the engineer on the best way to deploy.

**15:05** · At this point, it goes back again to the human being to review and merge the PR before it goes to production with, again, that New Relic telemetry, which helps ensure that we have a continuous cycle of improvement.

**15:18** · And what I really want to call out here is that, you see, there's only two aspects where the human is really involved.

**15:25** · Everything else is running by the agent's end to end.

**15:33** · Now let's go through what the reviewer actually sees.

**15:36** · And this is an example commit history for our Next.js migration for our developer portal.

**15:42** · I'm going to show you in a moment.

**15:44** · And you can see here the initial build the plan and you can see feedback from all of the agents, including security, accessibility, code review and testing.

**15:54** · And each one of these agents has provided a fix with a labeled commit.

**16:02** · You can't see it on this page.

**16:03** · But one thing we also provide our engineers is a consolidated summary from each of these agents.

**16:09** · So it's very straightforward for the engineer to understand exactly what's been changed.

**16:17** · This is because, of course, the human being remains in the driver's seat, as we've talked about, and they then approve and merge.

**16:27** · Now we've talked a little bit about the importance of standards and how all the work that we've done to try to activate these across the organization.

**16:36** · So let's dive into these a little bit and how we've incorporated it with our agents.

**16:43** · So first security. This agent ensures that best practices for Owasp and common vulnerabilities and exposure are in place.

### Enforcing standards and quality gates

**16:52** · It audits and conducts secret scans which are fixed by severity.

**16:59** · Accessibility. This agent checks for wcaG 2.2 AA compliance.

**17:06** · They're checked in a real browser using playwright, and then it's fixed in the PR.

**17:13** · Performance. This agent uses playwright as well to measure according to Core Web vitals, how our applications are performing, and importantly, we always want to make sure this is measured, never estimated before it's fixed.

**17:30** · And again, we have observability.

**17:32** · This makes sure that any missing instrumentation is added.

**17:40** · And what we're trying to do is ensure that every time we have a new Repo, the team is set up right from the start to incorporate our standards in the right way.

**17:49** · So our agent strategy runs in parallel with our Repo strategy.

**17:54** · And our Repo templates are really just starter kits that are made available across the organization, so that we have one consistent degree of engineering baseline.

**18:05** · Now we have ten starter kits, nine of which are associated with some of the most common programing languages that Ellis and co like TypeScript to Swift.

**18:14** · And these help enforce best practices for CI, CD pipeline documentation and runbooks from day one.

**18:23** · We have agents built in with agents.md files and Copilot instructions so agents know the Repo as soon as they arrive.

**18:34** · And you can only go as fast as you have good brakes.

**18:37** · And that's why we've built robust gates in our CI.

**18:41** · These include dependency reviews, tests, coverage, and New Relic preflight on every PR.

**18:49** · Last, we're using Copilot Agentic auto fix.

**18:53** · And this means where there's an issue in the CI workflow, the agent investigates that comes up with a solution and then pushes that to the engineer within the PR for approval.

**19:05** · Now, noticeably, everything we're talking about here is focused on new repos.

**19:09** · But we also have this tooling available for existing repos.

**19:13** · Of course, we have a lot I'm sure you do to the agent in this scenario.

**19:19** · Assesses the existing repo, looks at the templates, and identifies where there's gaps in terms of the approach.

**19:26** · It then drafts those PRS and sends it to the engineer for approval.

**19:31** · All of this work helps to ensure that we have a strong engineering practice with consistency, maintainability, delivery, confidence, and, of course, readiness for AI assisted development.

**19:46** · This is our internal marketplace and you're going to see four shelves here.

### Internal marketplace and reusability

**19:51** · This is our Custom agents skills Prompts and MCP Servers.

**19:56** · And this is available to every engineer in the company.

**20:00** · There's 24 agents, 19 skills and 15 MCP Servers.

**20:05** · These are all rated by the engineers who use them. You can see that here.

**20:09** · The stars, the ability to leave comments and review.

**20:12** · And the goal of that is to ensure that we're driving to reusability and accessibility across the organization to reduce time to value.

**20:22** · These are shared and VS Code and GitHub as well.

**20:25** · And everything here is available with one click.

**20:31** · So we've talked about process, we've talked about platform.

### Change management and team adoption

**20:34** · Let's talk about how we bring them together.

**20:40** · The tooling was really the easy part and the change management was the heavy lift in terms of the work.

**20:46** · And I think that makes sense when you're in a moment of time where the changes are seismic in terms of how you're expecting a role to transform.

**20:55** · And of course, understandably, our team had concerns about that, that we had to work through and support them and build that trust in terms of what all of this meant.

**21:05** · And we tried to do this in a few key ways.

**21:08** · So first, before day one of the workshop, we sent a Pre-read and we pulled documentation from across the industry in terms of what leading organizations were doing as regards an Agentic SDLC.

**21:21** · And we made sure that that was visible to the team.

**21:24** · We also polled sources like Gartner and McKinsey research as part of this and packaged it up. And the idea for this was to really empower them to think big, bold thoughts and not feel that it had to be mostly the same, but to instead transform the work that we were doing, not just drive small, incremental improvements.

**21:47** · We had a principal engineer who's an expert in AI embedded with the team and supporting them throughout the process.

**21:54** · So this meant things like sitting on their stand ups every day, being available on their chat, doing coaching sessions, generally acting like a player coach where he was available to partner with them on anything that was available and anything that they were struggling with.

**22:12** · We also had hands on training on their own code, so right from the start we were focusing them on things that actually mattered to them versus abstract problems in a sandbox.

**22:26** · And last, and this was something we did broadly to support AI adoption at the organization.

**22:32** · We've had developer velocity office hours, where anyone on the team can come ask ask questions in a safe space.

**22:39** · The team also walks through current capabilities that have just been released that we're launching, and walks through key examples that other teams are doing as well.

**22:49** · In terms of broader AI adoption.

**22:51** · There's also been a few things more we've been doing that have been successful.

**22:55** · We had an hackathon earlier this year as a way to which was just exclusively focused in terms of like AI use cases.

**23:03** · Every team who participated had to use AI, and that was a great opportunity for the teams to learn.

**23:09** · We did pre skilling in advance, and then they got to compete.

**23:13** · And there was a lot of engagement in terms of being able to do that.

**23:17** · And the results were amazing.

**23:19** · And a lot of it has actually already moved to production that what the team has developed.

**23:24** · We also are planning an AI focused conference next year as well.

**23:31** · These are the rules we run on, which are short enough to remember and sharp enough to settle arguments.

**23:37** · So first, as we've talked about humans as judgment agents on execution and really making sure that we're building this trust across our team, that what we want them to focus on is the ambiguous work, the areas where they really need to come to the table as human beings and bring that judgment, bring that taste, bring that expertise, and we'll pass off the route routine, manual tasks to the agents to take care of.

**24:04** · Next context lives where agents can see it.

**24:07** · The Repo and the ticket are durable.

**24:10** · Chat is not. Now, of course, as our understanding of agent knowledge continues to evolve.

**24:17** · Chad is absolutely going to be part of context, and we're not that far away from it, but we're not there personally yet.

**24:23** · And we weren't there when we started with Back Pocket.

**24:26** · So we wanted to be honest about this and set it as an expectation for the team.

**24:32** · Next, we have the same bar for agents and humans.

**24:35** · Everything clears the same gate for good.

**24:38** · This makes again, sure that we're living up to the standards and what looks like good engineering at Ellis and Co.

**24:44** · And last auditable always every agent action and human override is logged.

**24:50** · So we always know what's happening within the system.

**24:55** · So what changed for our engineers and what we measure.

### Measuring impact and lessons learned

**24:59** · Korn ferry did a white paper about six months ago where they talked about the fact that it was actually a lot of the highest performing people on a team who struggled with the adoption for AI.

**25:09** · Because if you've been successful your entire career with a set of skills, it becomes very hard to walk away from those skills which have continually given you that success and set you ahead in your organization.

**25:21** · So there was a lot there for people to unlearn, and it was a big transformation in that way.

**25:27** · And so there were things like spec driven development and reviewing agent output critically that we really needed to reinforce rituals as well. Changed stand up is no longer about status.

**25:39** · It's about open discussion and decisions and exceptions.

**25:44** · If you look at the numbers on the right hand side, that 51% improvement in throughput we were really pleased with.

**25:52** · We expected initially that actually the teams throughput would decline because again, this is a huge change. It's a big difference for people.

**26:00** · And it's fair to think that that's an adaptation that they would need a little bit of time to process.

**26:05** · So we were really pleased with this number right up front.

**26:09** · And the 54% pass rate was also great because that told us that quality was also improving.

**26:16** · And in particular, you can think of velocity and quality often as a paradox.

**26:21** · Where velocity in declines and quality improves or quality declines and velocity improves. It's really irregular that both could increase together.

**26:31** · And so these were great results for us that we were really happy with.

**26:34** · The other thing I'd call out as well is, of course, there's a conversation of that throughput increasing.

**26:41** · And what does that mean in terms of like, is that just generally, you know, agents creating more for the sake of creating more productivity does not necessarily correlate with the outcomes you want to achieve.

**26:52** · But we go back to the fact that, again, we released our product so much faster, the MVP versus the legacy M, v p.

**26:59** · And we're also seeing this high increase in pass rate last that 26% in terms of AI assisted PRS is where the team started.

**27:09** · So they already had some engagement and some exposure with AI.

**27:13** · And by the end of this very short window, they went up to 69%.

**27:17** · And this number has, of course, continued to grow as they've done the work.

**27:21** · But this was in line with the period of time that I'm talking about.

**27:24** · And ultimately, we want this, of course, to be 100%.

**27:30** · So what we learned and what's next?

**27:32** · So I showed you the commit history with all of the different agents operating.

**27:37** · And what we started out wanting to do was to have that be parallel where each agent could go and execute their tasks.

**27:45** · But what we saw was that introduced merge conflicts.

**27:49** · So instead we reverted to this approach of having everything parallel to drive that.

**27:54** · Now, very recently, we've actually changed that approach again, which is that each of these agents now leave comments and you have a helper agent come at the bottom, look at all of those comments and then fix it.

**28:06** · And that helps us get to more of that balance between having efficiency and a streamlined process, but without those merge conflicts.

**28:15** · So we also talked about ambiguity surfacing early by design.

**28:19** · It's very common for agents to run ahead with total confidence and then end up giving you something that didn't match your intent.

**28:26** · So that was something we really wanted to build into the system up front.

**28:31** · The first workshop was a big ask.

**28:33** · It was three days in the room, and it was about as many hours in terms of preparation heading into it, and then there was more time after that as well.

**28:42** · And it was extremely successful, but it was also a lot of time.

**28:47** · And so our next step is really thinking through how do we streamline this.

**28:51** · And we've continued to bring on new squads.

**28:53** · And I've done this workshop in as few as three hours and still had great results.

**28:57** · So we know it's possible to keep going in this direction.

**29:03** · And that's where we're expecting to see squads continue to onboard faster in the future.

### Conclusion and future outlook

**29:11** · So back to where we started.

**29:12** · Back to back pocket. As we talked about our conversation today was about the journey from the current state map covered in pain points to our beautiful new app launching now in Southeast Asia.

**29:25** · And we were really pleased with the 72% improvement that we were able to drive through all of this work.

**29:35** · So let me leave you with one ask before you start building agents.

**29:39** · Reimagine your process first.

**29:43** · Don't put the new motor in the old factory.

**29:47** · In 1873, we reimagined workwear.

**29:50** · This year, we reimagined software with our amazing engineering team at Ellis and Co. Thank you so much for your attention today, and thank you all for joining me.

**29:59** · I'll be at the after party down the hall in a little bit.