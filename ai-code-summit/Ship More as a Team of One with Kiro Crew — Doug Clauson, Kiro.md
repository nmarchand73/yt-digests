---
title: "Ship More as a Team of One with Kiro Crew — Doug Clauson, Kiro"
source: "https://www.youtube.com/watch?v=dhlpFrzDyoU"
author:
  - "[[AI Engineer]]"
published: 2026-12-11
created: 2026-12-14
description: "Faster coding agents can leave engineers stuck supervising more work. Doug Clauson shares how the Kiro Crew team moved from individual sessions to memory, schedules, pipelines and orchestration. He ex"
tags:
  - "clippings"
---
![](https://www.youtube.com/watch?v=dhlpFrzDyoU)

Faster coding agents can leave engineers stuck supervising more work. Doug Clauson shares how the Kiro Crew team moved from individual sessions to memory, schedules, pipelines and orchestration. He explains why tests, focused review gates and a clear review record matter as concurrency grows, then shows how subtracting code, limiting roadmap noise and checking releases help the team keep shipping useful software.  
  
Speaker info:  
\- https://www.linkedin.com/in/doug-clauson  
\- https://kiro.dev/crew/  
  
Timestamps:  
0:00 - Why faster agents need a different process  
3:09 - Kiro and Kiro Crew  
4:43 - Building Kiro Crew with the team  
6:55 - From one session to memory and pipelines  
9:37 - Ultra Mode and orchestration  
11:19 - Build confidence by testing everything  
12:13 - Review gates and the review record  
15:01 - Teach agents to subtract  
15:46 - Release gates and continuous security  
17:49 - Try the Kiro Crew workshop

## Transcript

### Why faster agents need a different process

**0:12** · I'm going to start with a question here today. How many people feel like they're getting everything that they could possibly get from their agents today?

**0:20** · And that the promise of AI for your team has been delivered and you're satisfied with where you are. Show of hands.

**0:27** · This is about what I usually see. Like there's very few people.

**0:32** · And for us at Amazon, it's actually the very same. Like when we first started this process, what happened is is we were seeing between 10 and 20% gains as I show on the chart over here, you know, 1.1 x to 1.2 x. And what we noticed was what was happening is as teams were bolting AI onto a process that they already had. So they're taking their normal process that they were doing, they're trying to attach some AI here, attach some AI there, and expecting that they're going to get this massive result out of it.

**0:58** · In addition, what we saw was teams were only shrinking the code generation phase. And as you all know, you guys are all experts in this, the code generation phase has gotten better and better and better as time has gone on. But there's a lot more to software development than just code generation.

**1:13** · We did a study in June. I I've published a blog post on or we published a blog post on it as well.

**1:19** · And in the study, we looked at teams who changed how they worked in our Amazon Stores division. And we we looked at what kind of returns were they getting on their AI investment. Many of these teams were going slower before they were able to go faster. But the median team was seeing a 4.5 x return in in terms of productivity improvement.

**1:36** · And specifically, what this was was normalized development velocity against that own team's historical baseline.

**1:43** · And we had some teams in the study who exceeded 10 x, right? So we're talking significantly more productive.

**1:49** · And what they did was just they changed the way they were working.

**1:52** · But I see this still so often and I just by your show of hands, the same thing, right? Where people don't feel like that promise of AI has been delivered yet.

**2:01** · My name is Doug Clausen. I'm a product manager on the Kiro team. And I've been on this AI dev tools journey really since the beginning.

**2:08** · And I still see, like I said, teams who aren't quite getting what they expect.

**2:13** · Now, as a PM on Kiro, I get asked literally the same two questions all the time. Like this is a story of my life and meetings. What are you shipping next?

**2:22** · They want to know like what are the new features, what new use cases might be enabled by those new features. And you know, I can walk through that and that's great.

**2:29** · The other question and oftentimes the more interesting one because everybody builds software slightly differently is are we doing this right? Like people feel like they've hit some sort of local maximum and they're scared that somebody else has figured out how to use the AI better than they have and they're just going to get surpassed.

**2:45** · We're actually going to spend today on the second question here, not the first question.

**2:49** · And I'm going to walk you through how one of our teams, our Kiro Crew team is shipping now thousands of PRs per week, the big lessons we learned on the way and sort of the process we went through to get to the where we are today.

**3:00** · And then at the end of this, I'm going to leave you with a workshop that if you want to try to build your own software factory in Kiro Crew, you can go and do that as well.

### Kiro and Kiro Crew

**3:09** · Excuse me. \[clears throat\] Now first off, just some bit of context on Kiro.

**3:12** · So Kiro is an agentic development system that lets you plan, build, and ship software with AI agents.

**3:18** · It works wherever you work. So up here, I'm showing you we have an IDE client, a CLI, a web, and a mobile client, and then I just talked just briefly, we have Kiro Crew as well.

**3:27** · Um we support a variety of models. So we have both the Anthropic models and the OpenAI models in in Kiro as well as some open weight models. I'll talk a little bit later how we use that and how that's been beneficial to us.

**3:40** · And just like the rest of AWS, we really push the barrier on cost performance. So when we start saving money and we make the models cheaper to run and the agents cheaper to run, we end up passing those savings onto you. So we're really happy with where Kiro has gotten on that Pareto front of sort of cost performance and cost effectiveness.

**3:57** · Excuse me. Now \[clears throat\] like I said, we're going to spend this day talking about Kiro Crew and Kiro Crew was built to run many Kiro agents at the same time.

**4:04** · It's all open source. It actually started internally as an internal Amazon product where some engineers grabbed our CLI and they're like, hey, we want to extend this. It was during the the whole open claw craze if anybody is has their Mac minis at home and they've been running those. It happened during that craze where people wanted to figure out how they could get these agents to be more like personal assistants. And so this mesh claw product internally was developed, got around 40,000 new internal Amazon developers on it in the first two months.

**4:32** · And so us at the Kiro team were like, hey, we should since it was built on Kiro, we should take that and extend it and release it. And so we've done that now.

**4:38** · And Kiro Crew has released its open source.

**4:42** · And if I talk about what what have we seen with the Kiro Crew team and on our team in terms of building and developing this, we we shipped on August 4th externally.

### Building Kiro Crew with the team

**4:52** · And again, it's open source so you can go look at all the source and look at all the PRs that came through.

**4:56** · We go by one philosophy that if we don't use it and love it, then we don't ship it.

**5:01** · Since we launched, we've merged about 16,500 PRs with a very small team.

**5:06** · Uh just last week, there was over 3,000 in a single week alone. Take contributions from external entities to both internal to Amazon and external to Amazon, people who just want to contribute and take a good idea with open source.

**5:19** · And if you look at the chart here, we sort of leveled out at around you know, if you look at just our shipping speed, we sort of leveled out at around uh high hundreds, 600 to 800 sort of the first few months we after we shipped.

**5:32** · And then you'll see in like 928, right?

**5:34** · All of a sudden we break a thousand again and then we're sort of hovering around I'll average it out in my head and say 1.2 k-ish, right?

**5:41** · And then you can see we made another step function improvement. And while I'm showing you PRs on this chart, what we really care about among the team is not necessarily the PRs, but we care about how many sessions can an individual developer operate at the same time.

**5:56** · And I want to be clear that like this is not a one size fits all thing. So as I walk through this, just keep that in mind that that what works for us may not work for you. And so you should challenge, you know, what are you doing that you could take, or you could learn from this.

**6:08** · Uh, last thing on this one, about one in 10 of these is features.

**6:12** · So I always get asked like, man, 3,300 features, that's a lot of features in a week. Well, no, it's not all features, right? This is what shipping with speed looks like. Um, a lot of So I get asked, okay, if So about one in 10 of these is a feature, so about 10%.

**6:26** · And so if 10% are a feature, what are the other 90%? Well, they're For us, it's tests. Test is a big part of what we do.

**6:33** · It's uh, I'll say paper cut fixes for things we've already shipped that we're just sort of learning about how it it's getting used and we're massaging it a little bit.

**6:42** · Uh, it's bug fixes as well, and that's really what shipping at a high speed with velocity looks like, right? It It's not all new features, but if you just think about 10% of our features, there's still hundreds of features, new features being shipped over this timeline.

### From one session to memory and pipelines

**6:55** · \[clears throat\] If I think about um, sort of how do we evolve with our development cycle, we started If If I go back to when our CLI product initially launched, it was one session, one person. So I'm sure many of us experienced this when these new agents came out and I was typing and it would then work and then it would stop working and then I would type again, right? And we'd just go back and forth.

**7:15** · And then from that So that was one session, right? So we trying to optimize sessions per person.

**7:20** · Then we moved to parallel sessions where instead of just running one session, I'm looking at you know, maybe I'm running two or three, but I'm running them in the same manner, right?

**7:28** · And the problem with both of these is that if you make yourself the feedback loop, you are now the bottleneck, right?

**7:33** · These agents got faster long before you're going to be able to keep up.

**7:37** · And so these first two sessions I'm just going to kill in one chart here where it's, you know, we got to two or three sessions per person, but we sort of topped out.

**7:45** · Now stage three introduced memory and schedules, and with a memory a new session now all now all of a sudden knows your conventions, right? So implicit memories.

**7:53** · And then schedules make it so you don't have to kick all of the work off on your own. Things can happen on a schedule.

**7:59** · The thing we learned here was that schedules only help if your machine is on. So in the previous phases, most of our engineers were running locally, right? As I'm sure many of you still today.

**8:08** · But moving to remote ends up making it so you'd no longer have to worry about is it going to run because I have an always-on machine.

**8:14** · Something we're very good at at AWS. So obviously we are running remote. Um but what happened then is this allowed us to sort of I'll say build up to between 10 and 20 sessions, right? And then we sort of plateaued again. We were unable to sort of break that barrier with just memory and schedules.

**8:30** · Because much of what we were doing uh was still being the glue between the sessions, right?

**8:36** · And then if we our next phase was a pipeline, but not a CI/CD pipeline like you might be thinking, but instead more like an assembly line.

**8:43** · Um I actually have uh my previous life I worked in aerospace. So a lot of assembly lines. And the hard thing with assembly lines is non-standard work, right? So if everything is exactly the same as it flows through the system, an assembly line works great.

**8:55** · As soon as you get non-standard work, all of a sudden it becomes difficult.

**8:58** · And I'm sure all of you know this, but software doesn't follow the exact same path every time.

**9:03** · And so what we found our own teams doing then was this I sorry, this got us to maybe like 30 20 30 40 sessions-ish.

**9:11** · But what happened was is our team was then trying to unblock the assembly line or the pipeline, right?

**9:16** · So as things came up, if we thought something was a small issue and then it turned into a big issue, sometimes the assembly line would be stuck. Somebody would have to come in and unblock that thing. Maybe you restart it, maybe you replan it.

**9:27** · Um and so this this is only going to carry us so far because again, we are in the midst of the agent. We're blocking the agent more than the agent wants to work.

### Ultra Mode and orchestration

**9:37** · And so what did we do for that? Well, we launched a thing called Ultra Mode. Um Ultra Mode is still just to be clear, if you go try it and you look for it, it's still in a developer uh preview. So it's behind a feature flag. But because it's open source, the code is all there if you want to go try it, you can you can try it out.

**9:52** · Uh as I said up front, if we don't love it, we don't ship it. So we're still sort of finishing putting the finishing touches on this one.

**9:59** · But I wanted to talk about it anyway because it takes you from being what we did was if you look at this uh middle part here um where we are the person driving the effort, these are the things that we might have been doing. So watching for problems was one of the biggest ones and then trying to fix the assembly line when the problem came up.

**10:15** · Maybe you're judging a result or you're deciding what to do next.

**10:19** · Ultramode does is it does that job for you, right? So, you put an agent on top of your agents that then is responsible for doing that, defining the goal based on whatever you're trying to accomplish, starting things, watching for problems, unsticking things.

**10:32** · And this this is getting us today to 50 plus sessions. And so if you think about where we started with a single session and a single person, now if a single developer is doing 50 plus sessions, that's how you get that sort of the volume and the PR chart I showed you earlier.

**10:48** · And we can already see the next wall that's coming.

**10:51** · Um the orchestrator is working with other orchestrators and then the governance around what you want that to be and the guard rails become even more important, right?

**11:00** · So again, that's how we got the volume.

**11:01** · Those were the five phases we went through. Ultramode has been a game changer for us as was the assembly line.

**11:07** · And and I invite you to try those ideas if you think they might work for you.

**11:11** · The next thing I wanted to talk about though was how do we what did we learn from this? Like what are the biggest things that prevented us from shipping quickly?

### Build confidence by testing everything

**11:19** · The first one is test everything. And now this is no this is not a new lesson, right? Everybody in software knows this.

**11:25** · We should be doing this.

**11:27** · But I still see people too often um discount the value this is providing.

**11:32** · And this is going to build in with the next one that I have behind this around reviews. Like if you think about where do you get confidence to ship something?

**11:39** · I think many people still feel like, hey, I get confidence because I looked at all of the code and I know exactly what that code does.

**11:45** · Again, if you do that, like maybe that's a good thing, but where we have gotten our confidence and Amazon's always been very test driven um is from the tests because you might not be able to look at something every time, but you can certainly test something every time in the exact same way and test the result, right? And come out with the result.

**12:04** · And so for us again, quality really becomes a testing problem and we're spending a significant portion of our time, around 20% just on testing today.

### Review gates and the review record

**12:13** · The other big thing we learned, and this is a bigger one and and also a contentious topic is is reviews.

**12:19** · So, quick show of hands. How many people have done a review with an agent thinking that there's going to be like one or two comments and then you come back and you're like, oh my god, like this is terrible code, right? There's comments everywhere. We had the same problem. So, we originally wrote a a review agent that would review everything and our goal was to fix every single comment.

**12:39** · Well, as you guys I heard the laughter, so as you expect, you you submit changes or you submit a PR, you get the feedback on that PR, you come back to you submit it again after you fixed it. You come back and now it's three new things that weren't even tested weren't even told about before and it's four things on the things you already fixed. You submit it again and and this cycle just continues to repeat.

**12:59** · So, what we've done with reviews is now we categorize the review reviews or triage them into blocking and non-blocking issues. So, for example, something that breaks the build. Um if there's something obviously that breaks the build, that's a blocking thing and we need to go fix that before we merge this PR.

**13:14** · Changing a variable name, not a big deal. We'll take care of that later, so we let those things slide through.

**13:20** · The other thing that we've done with reviews is we \[clears throat\] want to have fast fast feedback for an agent and as you can see by the process here that I'll walk you through in a second, this is not that fast.

**13:28** · Uh and so we have a fast gate that really double checks things really quickly to make sure that the things are in the right folders before we move on to our reviews.

**13:35** · We have six reviewers actually that run.

**13:37** · Two code reviewers, both in different models with different model families.

**13:42** · Um intended and the intent there is to really find to not make sure you don't have a model gap, right? So that the model wasn't trained on something that we don't catch. This is where we use the um Anthropic and OpenAI models or an open weight model to be those uh levers.

**13:54** · We run a design review that asks, does this thing have the right shape? Meaning is what I'm building like if I'm adding another cache in this PR, can the cache I already have take care of this issue or not?

**14:06** · We have a first principles review that says, is this change addressing the real problem? Um we have a UX review as well that if you're making a let's say you're creating a new air message, we have an agent decide whether or not that air message the human will know what to do with that air message based on what you've we've published.

**14:22** · And then we're consistently tightening our security posture.

**14:25** · Now each one of these reviewers gets one vote. It's either yes or no. It's red or it's green. If everything's green, it goes on to merge. If not, we go to a prepare PR skill that's in the repo so you can check this skill out if you want.

**14:36** · And that prepare PR skill then tries to resolve the issues as we go.

**14:41** · The third lesson and sorry, on the reviews one more thing. Like I said, we stopped reviewing code a long time ago.

**14:46** · We have moved on and what we're responsible for is not the code itself.

**14:50** · See if this actually goes back. It does.

**14:52** · What we are responsible for is the review record. Did it follow the process as we expected? And did we get the results we wanted? If not, we fix the review process.

### Teach agents to subtract

**15:01** · Two other things. So um one, the over engineering problem. So we have a specific role to teach our agents to subtract, not just add. And so we try to remove code from the process as we go to prevent that over engineering.

**15:14** · We use that same philosophy on our roadmap as well where saying yes is becoming very cheap or has become very cheap, right? It's very easy for us now with code to say like yes, I'll do that and I'll do all of these things whereas we used to have to be very particular about what we were going to build.

**15:28** · The problem with saying yes all the time is that you might lose your product shape and we're already seeing this in in Kiro Kribit that it's moving so fast and so quickly that you don't want your users to get caught in the noise. And so again, use the same principle on the roadmap is what we do.

**15:43** · And then last thing on lessons is you're not done once you merge a PR, right? There's still other phases. And so for us merging is not the last check that we do.

### Release gates and continuous security

**15:52** · Instead, we run a release gate where the agent will download the repo.

**15:55** · It installs it, runs it, and then checks the core flows to make sure that the overall system is still in good shape before we would do a release.

**16:03** · And then we do security all the time as well. So we have uh every hour every day and always on, every hour against our security guidance, every day against an AppSec review, and then always on pen test agent.

**16:14** · So again, merging is not the end of the process. You have to crunch everything down.

**16:19** · So I'm going to come back to where I started. Um, are you getting everything from your agent?

**16:23** · And many of us don't feel like we are yet.

**16:26** · And what I'm going to offer here today, or I've tried to offer is the agent was fast enough to work on this a long time ago, and it's only getting better and better and better.

**16:35** · And so what what we have been doing is challenging how we work and figuring out like where are we preventing the agent from working as quickly as possible.

**16:43** · And I've given you numerous examples today. Again, I'll just c- call a couple of them here. So, it started with our attention span, right? When I was the feedback loop, I could no longer ship because I was the feedback loop. When I wasn't there, the agent stopped working.

**16:55** · The laptop lid closing, all of a sudden you lose your connection, moving to remote can solve that, right?

**17:00** · The fixed pipeline with a fixed shape that can't respond when things go slightly off path. Again, how do you fix that? You We fixed it with an orchestrator, Ultramode.

**17:09** · The endless reviews that I think I've gone into probably more depth than you were interested in, but uh the endless review cycle and then the loop that only adds, right? The loop that only adds things to it and doesn't try to subtract.

**17:22** · And so I'll leave you with I also want to be clear that like this is going to be a continual uh adjustment, right?

**17:28** · This is not like this may be what works for us today. I promise you another month we're going to find something else that works on it. We're going to continue to evolve significantly. But like I said in the beginning, the pace that we're finally able to deliver at, I feel like for us is that finally we're we're meeting that promise of AI and and but I still see this disparity among other teams.

**17:47** · And so like I said, I'm going to leave you with this. If you're interested uh in trying Kiro Crew and building your own software factory, uh scan this QR code. It's a workshop. Um, we have a pretty generous free trial on Kiro, so you can go sign up for a free trial, go install Kiro Crew, um and you'll be off and running.

### Try the Kiro Crew workshop

**18:05** · Uh, and if you don't If you want to try Like I said, if you want to try Kiro Crew, you can do that. The same free trial works across all of the products.

**18:10** · So, the IDE, the CLI, the web client, the mobile client, uh try them all with that free trial.

**18:15** · And with that, I'm excited to see what you all build. I appreciate the time. Thank you. Enjoy the rest of the conference.

**18:21** · \[applause\]